const uploadBox = document.getElementById('uploadBox');
const fileInput = document.getElementById('resumeFile');
const fileNameDisplay = document.getElementById('fileName');
const uploadForm = document.getElementById('uploadForm');
const resultsContainer = document.getElementById('results');
const analyzeBtn = document.getElementById('analyzeBtn');
const btnText = document.getElementById('btnText');
const btnLoader = document.getElementById('btnLoader');

uploadBox.addEventListener('click', () => {
    fileInput.click();
});

uploadBox.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadBox.style.borderColor = '#764ba2';
    uploadBox.style.background = '#f9f9ff';
});

uploadBox.addEventListener('dragleave', () => {
    uploadBox.style.borderColor = '#667eea';
    uploadBox.style.background = 'white';
});

uploadBox.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadBox.style.borderColor = '#667eea';
    uploadBox.style.background = 'white';
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        fileInput.files = files;
        displayFileName(files[0]);
    }
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        displayFileName(e.target.files[0]);
    }
});

function displayFileName(file) {
    const fileName = file.name;
    const fileSize = (file.size / 1024 / 1024).toFixed(2);
    fileNameDisplay.textContent = `Selected: ${fileName} (${fileSize} MB)`;
}

uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    if (!fileInput.files[0]) {
        alert('Please select a file');
        return;
    }
    
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline-block';
    analyzeBtn.disabled = true;
    
    const formData = new FormData();
    formData.append('resume', fileInput.files[0]);
    
    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.error) {
            alert('Error: ' + data.error);
        } else {
            displayResults(data);
        }
    } catch (error) {
        alert('Error uploading resume: ' + error.message);
    } finally {
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
        analyzeBtn.disabled = false;
    }
});

function displayResults(data) {
    document.getElementById('candidateName').textContent = data.name || 'Candidate';
    document.getElementById('candidateEmail').textContent = data.email ? `📧 ${data.email}` : '';
    document.getElementById('candidatePhone').textContent = data.phone ? `📱 ${data.phone}` : '';
    
    const score = Math.round(data.score);
    document.getElementById('scoreValue').textContent = score;
    
    const circle = document.getElementById('scoreCircle');
    const circumference = 2 * Math.PI * 90;
    const offset = circumference - (score / 100) * circumference;
    circle.style.strokeDashoffset = offset;
    
    if (score >= 75) {
        circle.style.stroke = '#4CAF50';
    } else if (score >= 50) {
        circle.style.stroke = '#FF9800';
    } else {
        circle.style.stroke = '#f44336';
    }
    
    const statusMessage = document.getElementById('statusMessage');
    if (data.status === 'shortlisted') {
        statusMessage.className = 'status-message success';
        statusMessage.innerHTML = '🎉 <strong>Congratulations!</strong> You have been shortlisted for the interview.';
    } else {
        statusMessage.className = 'status-message danger';
        statusMessage.innerHTML = '❌ Your resume is not ATS-friendly. Please review and resubmit with improvements.';
    }
    
    const breakdown = data.breakdown;
    updateProgressBar('keywordBar', 'keywordScore', breakdown.keyword_score, 30);
    updateProgressBar('educationBar', 'educationScore', breakdown.education_score, 20);
    updateProgressBar('experienceBar', 'experienceScore', breakdown.experience_score, 25);
    updateProgressBar('formatBar', 'formatScore', breakdown.format_score, 15);
    updateProgressBar('aiBar', 'aiScore', breakdown.ai_score, 10);
    
    const suggestionsList = document.getElementById('suggestionsList');
    suggestionsList.innerHTML = '';
    data.suggestions.forEach(suggestion => {
        const li = document.createElement('li');
        li.textContent = suggestion;
        suggestionsList.appendChild(li);
    });
    
    const emailStatus = document.getElementById('emailStatus');
    if (data.email_sent) {
        emailStatus.className = 'email-status success';
        emailStatus.textContent = '✉️ ' + data.email_message;
    } else if (data.status === 'shortlisted' && data.email) {
        emailStatus.className = 'email-status warning';
        emailStatus.textContent = '⚠️ ' + data.email_message;
    } else {
        emailStatus.textContent = '';
    }
    
    resultsContainer.style.display = 'block';
    resultsContainer.scrollIntoView({ behavior: 'smooth' });
}

function updateProgressBar(barId, scoreId, score, maxScore) {
    const percentage = (score / maxScore) * 100;
    document.getElementById(barId).style.width = percentage + '%';
    document.getElementById(scoreId).textContent = `${score.toFixed(1)}/${maxScore}`;
}
