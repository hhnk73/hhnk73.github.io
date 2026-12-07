const buttons = document.querySelectorAll('[data-lang]');
const english = document.getElementById('english');
const russian = document.getElementById('russian');
const saveButton = document.querySelector('.save');

const resumes = {
    en: {
        path: 'assets/ALEXEY_SHMELEV.pdf?v=5',
        filename: 'ALEXEY_SHMELEV.pdf',
        label: 'Save'
    },
    ru: {
        path: 'assets/ALEXEY_SHMELEV_RU.pdf?v=5',
        filename: 'АЛЕКСЕЙ_ШМЕЛЕВ.pdf',
        label: 'Скачать'
    }
};

function setLanguage(value) {
    const lang = value === 'ru' ? 'ru' : 'en';

    document.documentElement.lang = lang;

    english.hidden = lang !== 'en';
    russian.hidden = lang !== 'ru';

    buttons.forEach(button => {
        button.setAttribute(
            'aria-pressed',
            String(button.dataset.lang === lang)
        );
    });

    saveButton.href = resumes[lang].path;
    saveButton.download = resumes[lang].filename;
    saveButton.textContent = resumes[lang].label;

    try {
        localStorage.setItem('resume-language', lang);
    } catch (_) {}
}

buttons.forEach(button => {
    button.addEventListener('click', () => {
        setLanguage(button.dataset.lang);
    });
});

let saved = 'en';

try {
    saved = localStorage.getItem('resume-language') || 'en';
} catch (_) {}

setLanguage(saved);