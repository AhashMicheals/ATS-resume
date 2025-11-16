async function loadStats() {
    try {
        const response = await fetch('/api/stats');
        const stats = await response.json();
        
        document.getElementById('totalCandidates').textContent = stats.total;
        document.getElementById('shortlistedCount').textContent = stats.shortlisted;
        document.getElementById('rejectedCount').textContent = stats.rejected;
        document.getElementById('avgScore').textContent = stats.avg_score + '%';
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

async function loadCandidates() {
    try {
        const response = await fetch('/api/candidates/shortlisted');
        const candidates = await response.json();
        
        const tbody = document.getElementById('candidatesTableBody');
        
        if (candidates.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="no-data">No shortlisted candidates yet</td></tr>';
            return;
        }
        
        tbody.innerHTML = '';
        
        candidates.forEach(candidate => {
            const tr = document.createElement('tr');
            
            const date = new Date(candidate.timestamp).toLocaleDateString();
            const score = Math.round(candidate.score);
            
            let scoreClass = 'low';
            if (score >= 75) scoreClass = 'high';
            else if (score >= 50) scoreClass = 'medium';
            
            tr.innerHTML = `
                <td><strong>${candidate.name || 'N/A'}</strong></td>
                <td>${candidate.email || 'N/A'}</td>
                <td>${candidate.phone || 'N/A'}</td>
                <td><span class="score-badge ${scoreClass}">${score}%</span></td>
                <td>${date}</td>
                <td>
                    <button class="btn btn-success" onclick="downloadResume('${candidate.id}')">
                        Download Resume
                    </button>
                </td>
            `;
            
            tbody.appendChild(tr);
        });
    } catch (error) {
        console.error('Error loading candidates:', error);
        document.getElementById('candidatesTableBody').innerHTML = 
            '<tr><td colspan="6" class="no-data">Error loading candidates</td></tr>';
    }
}

function downloadResume(candidateId) {
    window.location.href = `/api/download/${candidateId}`;
}

loadStats();
loadCandidates();

setInterval(loadStats, 30000);
setInterval(loadCandidates, 30000);
