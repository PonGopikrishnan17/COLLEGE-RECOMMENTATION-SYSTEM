function predict() {
    // Clear previous results
    document.getElementById('result').innerHTML = 'Loading...';
    document.getElementById('error').innerHTML = '';

    // Get values
    const math = parseFloat(document.getElementById('math').value);
    const physics = parseFloat(document.getElementById('physics').value);
    const chemistry = parseFloat(document.getElementById('chemistry').value);
    const caste = document.getElementById('caste').value;
    const interested_college = document.getElementById('interested_college').value;

    // Validation
    if (!math || !physics || !chemistry || !caste || math > 100 || physics > 100 || chemistry > 100 || math < 0 || physics < 0 || chemistry < 0) {
        document.getElementById('error').innerHTML = 'Please fill all marks (0-100) and caste correctly.';
        return;
    }

    const data = {
        math: math,
        physics: physics,
        chemistry: chemistry,
        caste: caste
    };
    if (interested_college) {
        data.interested_college = interested_college;
    }

    fetch('http://127.0.0.1:5000/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(data)
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        return response.json();
    })
    .then(data => {
        let html = `
            📊 Cutoff: ${data.cutoff.toFixed(1)}<br>
            🎯 Final Cutoff: ${data.final_cutoff.toFixed(1)}<br>
            🏫 ML Predicted: ${data.predicted_college}<br>
            ✅ Suggested: ${data.suggested_college}
        `;
        if (data.eligible !== undefined) {
            html += `<br><strong>${data.eligibility_message}</strong>`;
        }
        document.getElementById('result').innerHTML = html;
    })
    .catch(error => {
        console.error('Fetch error:', error);
        document.getElementById('error').innerHTML = `Error: ${error.message}. Check console (F12), backend running, no empty fields.`;
    });
}
