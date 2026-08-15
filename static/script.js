const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const browseBtn = document.getElementById('browseBtn');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const removeFile = document.getElementById('removeFile');
const analyzeBtn = document.getElementById('analyzeBtn');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');
const errorMessage = document.getElementById('errorMessage');
const retryBtn = document.getElementById('retryBtn');

let selectedFile = null;

uploadArea.addEventListener('click', (e) => {
    if (e.target !== browseBtn && e.target !== removeFile) {
        fileInput.click();
    }
});

browseBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    fileInput.click();
});

fileInput.addEventListener('change', handleFileSelect);

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('dragover');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('dragover');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    if (e.dataTransfer.files.length) {
        handleFile(e.dataTransfer.files[0]);
    }
});

removeFile.addEventListener('click', () => {
    resetUpload();
});

analyzeBtn.addEventListener('click', analyzeResume);

retryBtn.addEventListener('click', () => {
    errorSection.hidden = true;
    uploadArea.hidden = false;
    analyzeBtn.hidden = false;
    resetUpload();
});

function handleFileSelect(e) {
    if (e.target.files.length) {
        handleFile(e.target.files[0]);
    }
}

function handleFile(file) {
    const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'];
    const maxSize = 10 * 1024 * 1024;

    if (!validTypes.includes(file.type)) {
        showError('Invalid file type. Please upload a PDF or DOCX file.');
        return;
    }

    if (file.size > maxSize) {
        showError('File too large. Maximum size is 10MB.');
        return;
    }

    selectedFile = file;
    fileName.textContent = file.name;
    uploadArea.hidden = true;
    fileInfo.hidden = false;
    analyzeBtn.disabled = false;
    analyzeBtn.hidden = false;
}

function resetUpload() {
    selectedFile = null;
    fileInput.value = '';
    uploadArea.hidden = false;
    fileInfo.hidden = true;
    analyzeBtn.disabled = true;
    analyzeBtn.hidden = false;
    resultsSection.hidden = true;
    errorSection.hidden = true;
}

async function analyzeResume() {
    if (!selectedFile) return;

    analyzeBtn.hidden = true;
    loadingSection.hidden = false;
    errorSection.hidden = true;
    resultsSection.hidden = true;

    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
        const response = await fetch('/api/analyze', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!data.success) {
            throw new Error(data.error || 'Analysis failed');
        }

        displayResults(data.analysis);
    } catch (err) {
        showError(err.message);
    } finally {
        loadingSection.hidden = true;
    }
}

function displayResults(analysis) {
    document.getElementById('atsScoreValue').textContent = analysis.ats_score;
    document.getElementById('overallScoreValue').textContent = analysis.overall_score;

    const atsCircle = document.getElementById('atsScoreCircle');
    const overallCircle = document.getElementById('overallScoreCircle');
    atsCircle.style.setProperty('--score', `${(analysis.ats_score / 100) * 360}deg`);
    overallCircle.style.setProperty('--score', `${(analysis.overall_score / 100) * 360}deg`);

    renderSkills('technicalSkills', analysis.technical_skills);
    renderSkills('softSkills', analysis.soft_skills);
    renderEducation(analysis.education);
    renderCertifications(analysis.certifications);
    renderProjects(analysis.projects);
    renderWorkExperience(analysis.work_experience);
    renderTags('jobRoles', analysis.suitable_job_roles);
    renderTags('recommendedSkills', analysis.recommended_skills);
    renderTags('missingSkills', analysis.missing_skills);
    renderList('strengths', analysis.strengths);
    renderList('weaknesses', analysis.weaknesses);
    renderOrderedList('improvements', analysis.improvement_suggestions);

    resultsSection.hidden = false;
}

function renderSkills(containerId, skills) {
    const container = document.getElementById(containerId);
    container.innerHTML = '';
    skills.forEach(skill => {
        const tag = document.createElement('span');
        tag.className = 'skill-tag';
        tag.innerHTML = `${skill.name} <span class="confidence">${Math.round(skill.confidence * 100)}%</span>`;
        container.appendChild(tag);
    });
    if (skills.length === 0) {
        container.innerHTML = '<p style="color: #999;">None found</p>';
    }
}

function renderEducation(education) {
    const container = document.getElementById('education');
    container.innerHTML = '';
    education.forEach(edu => {
        const div = document.createElement('div');
        div.className = 'education-item';
        div.innerHTML = `
            <div class="item-title">${edu.degree}</div>
            <div class="item-subtitle">${edu.institution}${edu.year ? ` • ${edu.year}` : ''}</div>
            ${edu.field_of_study ? `<div class="item-detail">${edu.field_of_study}</div>` : ''}
        `;
        container.appendChild(div);
    });
    if (education.length === 0) container.innerHTML = '<p style="color: #999;">None found</p>';
}

function renderCertifications(certs) {
    const container = document.getElementById('certifications');
    container.innerHTML = '';
    certs.forEach(cert => {
        const div = document.createElement('div');
        div.className = 'cert-item';
        div.innerHTML = `
            <div class="item-title">${cert.name}</div>
            <div class="item-subtitle">${cert.issuer}${cert.year ? ` • ${cert.year}` : ''}</div>
            ${cert.expiry ? `<div class="item-detail">Expires: ${cert.expiry}</div>` : ''}
        `;
        container.appendChild(div);
    });
    if (certs.length === 0) container.innerHTML = '<p style="color: #999;">None found</p>';
}

function renderProjects(projects) {
    const container = document.getElementById('projects');
    container.innerHTML = '';
    projects.forEach(proj => {
        const div = document.createElement('div');
        div.className = 'project-item';
        div.innerHTML = `
            <div class="item-title">${proj.name}</div>
            <div class="item-detail">${proj.description}</div>
            ${proj.technologies.length ? `<div class="tech-list">${proj.technologies.map(t => `<span class="tech-tag">${t}</span>`).join('')}</div>` : ''}
            ${proj.url ? `<a href="${proj.url}" target="_blank" class="item-detail">View Project →</a>` : ''}
        `;
        container.appendChild(div);
    });
    if (projects.length === 0) container.innerHTML = '<p style="color: #999;">None found</p>';
}

function renderWorkExperience(experience) {
    const container = document.getElementById('workExperience');
    container.innerHTML = '';
    experience.forEach(exp => {
        const div = document.createElement('div');
        div.className = 'experience-item';
        div.innerHTML = `
            <div class="item-title">${exp.title}</div>
            <div class="item-subtitle">${exp.company}${exp.location ? ` • ${exp.location}` : ''} • ${exp.start_date} - ${exp.end_date || 'Present'}</div>
            <ul style="margin-top: 8px; padding-left: 20px;">
                ${exp.description.map(d => `<li>${d}</li>`).join('')}
            </ul>
        `;
        container.appendChild(div);
    });
    if (experience.length === 0) container.innerHTML = '<p style="color: #999;">None found</p>';
}

function renderTags(containerId, items) {
    const container = document.getElementById(containerId);
    container.innerHTML = '';
    items.forEach(item => {
        const tag = document.createElement('span');
        tag.className = 'tag';
        tag.textContent = item;
        container.appendChild(tag);
    });
    if (items.length === 0) container.innerHTML = '<p style="color: #999;">None</p>';
}

function renderList(containerId, items) {
    const container = document.getElementById(containerId);
    container.innerHTML = '';
    items.forEach(item => {
        const li = document.createElement('li');
        li.textContent = item;
        container.appendChild(li);
    });
    if (items.length === 0) container.innerHTML = '<li style="color: #999;">None</li>';
}

function renderOrderedList(containerId, items) {
    const container = document.getElementById(containerId);
    container.innerHTML = '';
    items.forEach(item => {
        const li = document.createElement('li');
        li.textContent = item;
        container.appendChild(li);
    });
    if (items.length === 0) container.innerHTML = '<li style="color: #999;">None</li>';
}

function showError(message) {
    loadingSection.hidden = true;
    errorMessage.textContent = message;
    errorSection.hidden = false;
    analyzeBtn.hidden = true;
}