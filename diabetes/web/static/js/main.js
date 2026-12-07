document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const predictBtn = document.getElementById('predict-btn');
    const btnText = predictBtn.querySelector('.btn-text');
    const loader = predictBtn.querySelector('.loader');
    
    const resultsContainer = document.getElementById('results-container');
    const predictionBanner = document.getElementById('prediction-banner');
    const predictionText = document.getElementById('prediction-text');
    const recommendationsList = document.getElementById('recommendations-list');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // UI Loading state
        predictBtn.disabled = true;
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        resultsContainer.classList.add('hidden');
        
        // Gather data
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());
        
        try {
            const response = await fetch('http://127.0.0.1:5000/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });
            
            const result = await response.json();
            
            if (response.ok) {
                displayResults(result);
            } else {
                alert(`Error: ${result.error}`);
            }
        } catch (error) {
            console.error('Error fetching prediction:', error);
            alert('Failed to connect to the prediction server. Make sure it is running.');
        } finally {
            // Restore UI state
            predictBtn.disabled = false;
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
        }
    });
    
    function displayResults(data) {
        // Reset classes
        predictionBanner.className = 'banner';
        
        if (data.prediction === 1) {
            predictionBanner.classList.add('high-risk');
            predictionText.textContent = `Result: High Risk of Diabetes (Probability: ${data.probability.toFixed(2)})`;
        } else {
            predictionBanner.classList.add('low-risk');
            predictionText.textContent = `Result: Low Risk of Diabetes (Probability: ${data.probability.toFixed(2)})`;
        }
        
        // Render recommendations
        recommendationsList.innerHTML = '';
        data.recommendations.forEach(rec => {
            const item = document.createElement('div');
            item.className = `rec-item rec-${rec.type}`;
            
            const title = document.createElement('h4');
            title.textContent = rec.title;
            
            const message = document.createElement('p');
            message.textContent = rec.message;
            
            item.appendChild(title);
            item.appendChild(message);
            recommendationsList.appendChild(item);
        });
        
        // Show results
        resultsContainer.classList.remove('hidden');
        
        // Smooth scroll to results
        resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
});
