// Smart Hospital - Main JavaScript
// ================================

document.addEventListener('DOMContentLoaded', function () {
    // Initialize all components
    initAlertDismiss();
    initFormValidation();
    initAnimations();
    initTestTypeSelection();
    initConfirmDialogs();
});

// ================================
// Alert Auto-Dismiss
// ================================
function initAlertDismiss() {
    const alerts = document.querySelectorAll('.alert');

    alerts.forEach(alert => {
        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            setTimeout(() => alert.remove(), 300);
        }, 5000);

        // Click to dismiss
        alert.style.cursor = 'pointer';
        alert.addEventListener('click', () => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            setTimeout(() => alert.remove(), 300);
        });
    });
}

// ================================
// Form Validation
// ================================
function initFormValidation() {
    const forms = document.querySelectorAll('form');

    forms.forEach(form => {
        form.addEventListener('submit', function (e) {
            const requiredInputs = form.querySelectorAll('[required]');
            let isValid = true;

            requiredInputs.forEach(input => {
                if (!input.value.trim()) {
                    isValid = false;
                    input.classList.add('is-invalid');
                    input.style.borderColor = 'var(--danger)';
                } else {
                    input.classList.remove('is-invalid');
                    input.style.borderColor = '';
                }
            });

            if (!isValid) {
                e.preventDefault();
                showToast('Please fill in all required fields', 'warning');
            }
        });

        // Clear validation on input
        form.querySelectorAll('input, select, textarea').forEach(input => {
            input.addEventListener('input', function () {
                this.classList.remove('is-invalid');
                this.style.borderColor = '';
            });
        });
    });
}

// ================================
// Animation Observer
// ================================
function initAnimations() {
    const animatedElements = document.querySelectorAll('.animate-fade-in, .animate-slide-up, .animate-scale-in');

    if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'none';
                }
            });
        }, { threshold: 0.1 });

        animatedElements.forEach(el => {
            el.style.opacity = '0';
            observer.observe(el);
        });
    }
}

// ================================
// Test Type Selection (Doctor Dashboard)
// ================================
function initTestTypeSelection() {
    const testTypeOptions = document.querySelectorAll('.test-type-option');

    testTypeOptions.forEach(option => {
        const checkbox = option.querySelector('input[type="checkbox"]');

        if (checkbox) {
            // Initial state
            if (checkbox.checked) {
                option.classList.add('selected');
            }

            // Click handler
            option.addEventListener('click', function (e) {
                if (e.target.tagName !== 'INPUT') {
                    checkbox.checked = !checkbox.checked;
                }
                option.classList.toggle('selected', checkbox.checked);
                updateTotalCost();
            });
        }
    });
}

// Calculate and display total cost
function updateTotalCost() {
    const checkedTests = document.querySelectorAll('.test-type-option input:checked');
    let total = 0;

    checkedTests.forEach(checkbox => {
        const option = checkbox.closest('.test-type-option');
        const costText = option.querySelector('.test-type-cost');
        if (costText) {
            const cost = parseFloat(costText.textContent.replace('$', ''));
            total += cost;
        }
    });

    const totalDisplay = document.getElementById('total-cost-display');
    if (totalDisplay) {
        totalDisplay.textContent = '$' + total.toFixed(2);
    }
}

// ================================
// Confirm Dialogs
// ================================
function initConfirmDialogs() {
    const deleteButtons = document.querySelectorAll('[data-confirm]');

    deleteButtons.forEach(button => {
        button.addEventListener('click', function (e) {
            const message = this.dataset.confirm || 'Are you sure?';
            if (!confirm(message)) {
                e.preventDefault();
            }
        });
    });
}

// ================================
// Toast Notifications
// ================================
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type}`;
    toast.style.cssText = `
        position: fixed;
        top: 100px;
        right: 20px;
        z-index: 10000;
        min-width: 300px;
        animation: slideIn 0.3s ease;
    `;
    toast.textContent = message;

    document.body.appendChild(toast);

    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(100px)';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// ================================
// Modal Functions
// ================================
function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'flex';
        modal.querySelector('.modal-content').classList.add('animate-scale-in');
        document.body.style.overflow = 'hidden';
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'none';
        document.body.style.overflow = '';
    }
}

// Close modal on overlay click
document.addEventListener('click', function (e) {
    if (e.target.classList.contains('modal-overlay')) {
        e.target.style.display = 'none';
        document.body.style.overflow = '';
    }
});

// Close modal on Escape key
document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
        const openModals = document.querySelectorAll('.modal-overlay');
        openModals.forEach(modal => {
            if (modal.style.display === 'flex') {
                modal.style.display = 'none';
                document.body.style.overflow = '';
            }
        });
    }
});

// ================================
// Loading State
// ================================
function showLoading(button) {
    const originalText = button.innerHTML;
    button.dataset.originalText = originalText;
    button.innerHTML = '<span class="spinner" style="width: 20px; height: 20px; border-width: 2px; margin: 0;"></span>';
    button.disabled = true;
}

function hideLoading(button) {
    button.innerHTML = button.dataset.originalText || 'Submit';
    button.disabled = false;
}

// ================================
// Real-time Status Refresh (For Lab Dashboard)
// ================================
function refreshStats() {
    fetch('/lab/api/statistics')
        .then(response => response.json())
        .then(data => {
            // Update stat values if elements exist
            const pendingEl = document.querySelector('[data-stat="pending"]');
            const processingEl = document.querySelector('[data-stat="processing"]');
            const completedEl = document.querySelector('[data-stat="completed"]');

            if (pendingEl) pendingEl.textContent = data.pending_count;
            if (processingEl) processingEl.textContent = data.processing_count;
            if (completedEl) completedEl.textContent = data.completed_today;
        })
        .catch(error => console.log('Stats refresh failed:', error));
}

// Auto-refresh stats every 30 seconds on lab dashboard
if (window.location.pathname.includes('/lab')) {
    setInterval(refreshStats, 30000);
}

// ================================
// Print Report Function
// ================================
function printReport() {
    window.print();
}

// ================================
// Copy to Clipboard
// ================================
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showToast('Copied to clipboard!', 'success');
    }).catch(err => {
        showToast('Failed to copy', 'danger');
    });
}

// ================================
// Date Formatting Helper
// ================================
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

// ================================
// Smooth Scroll to Element
// ================================
function scrollToElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}

// ================================
// Debounce Function (for search)
// ================================
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// ================================
// Search Input Enhancement
// ================================
const searchInputs = document.querySelectorAll('input[name="search_query"]');
searchInputs.forEach(input => {
    // Add clear button functionality
    input.addEventListener('input', function () {
        if (this.value.length > 0) {
            this.style.paddingRight = '2.5rem';
        } else {
            this.style.paddingRight = '';
        }
    });
});

console.log('🏥 Smart Hospital System - JavaScript Loaded');
