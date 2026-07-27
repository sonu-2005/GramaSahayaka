function startListening(fieldId) {
    const status = document.getElementById('voice-status');
    const spinner = document.getElementById('voice-spinner');
    const langSelect = document.getElementById('langSelect');
    const inputField = document.getElementById(fieldId);

    if (!inputField) return;

    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
        if (status) status.textContent = 'Voice recognition not supported in this browser.';
        alert('Voice recognition is not supported. Please type your request instead.');
        return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = langSelect ? langSelect.value : 'en-IN';
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onstart = () => {
        if (status) status.textContent = 'Listening... speak now';
        if (spinner) spinner.classList.remove('hidden');
    };

    recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        inputField.value = inputField.value
            ? inputField.value + ' ' + transcript
            : transcript;
        if (status) status.textContent = 'Voice input received!';
    };

    recognition.onerror = () => {
        if (status) status.textContent = 'Could not capture voice. Please try again.';
    };

    recognition.onend = () => {
        if (spinner) spinner.classList.add('hidden');
    };

    recognition.start();
}

function initGeolocation(fieldId) {
    const locationField = document.getElementById(fieldId || 'location');
    if (!locationField || !('geolocation' in navigator)) {
        if (locationField) locationField.placeholder = 'Enter your village or landmark';
        return;
    }

    navigator.geolocation.getCurrentPosition(
        (position) => {
            locationField.value = `Lat: ${position.coords.latitude.toFixed(5)}, Lon: ${position.coords.longitude.toFixed(5)}`;
            locationField.placeholder = 'GPS location captured';
        },
        () => {
            locationField.placeholder = 'Enter your village or landmark';
        }
    );
}

function initQuickVoice() {
    const startBtn = document.getElementById('start-record');
    const output = document.getElementById('output');
    const status = document.getElementById('voice-status');
    const spinner = document.getElementById('voice-spinner');
    const langSelect = document.getElementById('langSelect');

    if (!startBtn || !output) return;

    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
        startBtn.disabled = true;
        startBtn.title = 'Voice not supported in this browser';
        return;
    }

    startBtn.addEventListener('click', () => {
        const recognition = new SpeechRecognition();
        recognition.lang = langSelect ? langSelect.value : 'en-IN';
        recognition.interimResults = false;

        recognition.onstart = () => {
            if (status) status.textContent = 'Listening...';
            if (spinner) spinner.classList.remove('hidden');
            startBtn.classList.add('ring-4', 'ring-emerald-300');
        };

        recognition.onresult = (event) => {
            output.value = event.results[0][0].transcript;
            if (status) status.textContent = 'Got it! Review and submit.';
        };

        recognition.onerror = () => {
            if (status) status.textContent = 'Voice capture failed. Try again.';
        };

        recognition.onend = () => {
            if (spinner) spinner.classList.add('hidden');
            startBtn.classList.remove('ring-4', 'ring-emerald-300');
        };

        recognition.start();
    });
}

document.addEventListener('DOMContentLoaded', () => {
    initGeolocation('location');
    initQuickVoice();

    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    if (mobileMenuBtn && mobileMenu) {
        mobileMenuBtn.addEventListener('click', () => {
            mobileMenu.classList.toggle('hidden');
        });
    }
});
