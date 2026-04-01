/**
 * Hospital Management System - Main JavaScript
 * Global functionality and utilities
 */

// DOM Ready
document.addEventListener('DOMContentLoaded', function() {
    initNavigation();
    initMobileMenu();
    initFormValidation();
    initAutoHideAlerts();
    initSmoothScroll();
});

/**
 * Initialize navigation functionality
 */
function initNavigation() {
    // Active link highlighting
    const navLinks = document.querySelectorAll('.nav-link, .dashboard-sidebar-menu a');
    
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            // Remove active class from all links
            navLinks.forEach(l => l.classList.remove('active'));
            
            // Add active class to clicked link
            this.classList.add('active');
        });
    });
}

/**
 * Initialize mobile menu toggle
 */
function initMobileMenu() {
    const navbarToggler = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    const sidebarToggle = document.querySelector('.sidebar-toggle');
    const sidebar = document.querySelector('.dashboard-sidebar');

    if (navbarToggler && navbarCollapse) {
        navbarToggler.addEventListener('click', function() {
            const isCollapsed = navbarCollapse.classList.contains('collapse');
            if (isCollapsed) {
                navbarCollapse.classList.remove('collapse');
                navbarCollapse.classList.add('show');
            } else {
                navbarCollapse.classList.remove('show');
                navbarCollapse.classList.add('collapse');
            }
        });
    }

    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', function() {
            sidebar.classList.toggle('show');
        });

        // Close sidebar when clicking outside
        document.addEventListener('click', function(e) {
            if (!sidebar.contains(e.target) && !sidebarToggle.contains(e.target)) {
                sidebar.classList.remove('show');
            }
        });
    }
}

/**
 * Initialize form validation
 */
function initFormValidation() {
    const forms = document.querySelectorAll('form[data-validate]');
    
    forms.forEach(form => {
        const inputs = form.querySelectorAll('input, select, textarea');
        
        inputs.forEach(input => {
            // Required validation
            if (input.hasAttribute('required')) {
                input.addEventListener('blur', function() {
                    validateField(this);
                });
                
                input.addEventListener('input', function() {
                    if (this.value.trim() !== '') {
                        validateField(this, true);
                    }
                });
            }
            
            // Email validation
            if (input.type === 'email') {
                input.addEventListener('blur', function() {
                    validateEmail(this);
                });
            }
            
            // Password validation
            if (input.type === 'password' && input.hasAttribute('data-min-length')) {
                input.addEventListener('blur', function() {
                    validatePassword(this);
                });
            }
        });
    });
}

/**
 * Validate a field
 */
function validateField(field, isValid = false) {
    field.classList.remove('is-valid', 'is-invalid');
    
    if (isValid) {
        field.classList.add('is-valid');
    } else if (field.value.trim() === '') {
        field.classList.add('is-invalid');
    }
}

/**
 * Validate email format
 */
function validateEmail(field) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    const isValid = emailRegex.test(field.value);
    
    field.classList.remove('is-valid', 'is-invalid');
    
    if (isValid) {
        field.classList.add('is-valid');
    } else {
        field.classList.add('is-invalid');
    }
}

/**
 * Validate password length
 */
function validatePassword(field) {
    const minLength = field.getAttribute('data-min-length') || 6;
    const isValid = field.value.length >= minLength;
    
    field.classList.remove('is-valid', 'is-invalid');
    
    if (isValid) {
        field.classList.add('is-valid');
    } else {
        field.classList.add('is-invalid');
    }
}

/**
 * Auto-hide alerts after 5 seconds
 */
function initAutoHideAlerts() {
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
}

/**
 * Smooth scroll for anchor links
 */
function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

/**
 * Show loading spinner
 */
function showLoading(container) {
    if (!container) return;
    
    container.innerHTML = '<div class="spinner"></div>';
}

/**
 * Hide loading spinner
 */
function hideLoading(container) {
    if (!container) return;
    
    container.innerHTML = '';
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    const toastContainer = document.getElementById('toast-container');
    
    if (!toastContainer) {
        const container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
        document.body.appendChild(container);
    }
    
    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type} border-0`;
    toast.setAttribute('role', 'alert');
    toast.setAttribute('aria-live', 'assertive');
    toast.setAttribute('aria-atomic', 'true');
    
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">${message}</div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    
    document.getElementById('toast-container').appendChild(toast);
    
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
    
    // Remove toast after hidden
    toast.addEventListener('hidden.bs.toast', () => {
        toast.remove();
    });
}

/**
 * Confirm dialog
 */
function confirmDialog(message, callback) {
    if (window.confirm(message)) {
        callback(true);
    } else {
        callback(false);
    }
}

/**
 * Format date
 */
function formatDate(date) {
    if (!date) return '';
    
    const d = new Date(date);
    return d.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

/**
 * Format currency
 */
function formatCurrency(amount) {
    if (!amount) return '$0.00';
    
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

/**
 * Debounce function
 */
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

/**
 * Throttle function
 */
function throttle(func, limit) {
    let inThrottle;
    return function(...args) {
        if (!inThrottle) {
            func.apply(this, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

/**
 * Get element by selector
 */
function $(selector) {
    return document.querySelector(selector);
}

/**
 * Get all elements by selector
 */
function $$(selector) {
    return document.querySelectorAll(selector);
}

/**
 * Prevent default event
 */
function preventDefault(e) {
    e.preventDefault();
}

/**
 * Stop propagation
 */
function stopPropagation(e) {
    e.stopPropagation();
}

/**
 * Add event listener with options
 */
function on(element, event, handler, options) {
    element.addEventListener(event, handler, options);
}

/**
 * Remove event listener
 */
function off(element, event, handler) {
    element.removeEventListener(event, handler);
}

/**
 * Toggle class
 */
function toggleClass(element, className) {
    element.classList.toggle(className);
}

/**
 * Set element style
 */
function setStyle(element, property, value) {
    element.style[property] = value;
}

/**
 * Get element style
 */
function getStyle(element, property) {
    return window.getComputedStyle(element, null).getPropertyValue(property);
}

/**
 * Show modal
 */
function showModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        const bsModal = new bootstrap.Modal(modal);
        bsModal.show();
    }
}

/**
 * Hide modal
 */
function hideModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        const bsModal = bootstrap.Modal.getInstance(modal);
        if (bsModal) {
            bsModal.hide();
        }
    }
}

/**
 * Initialize search functionality
 */
function initSearch() {
    const searchInput = document.getElementById('search-input');
    const searchResults = document.getElementById('search-results');
    
    if (searchInput && searchResults) {
        let timeout;
        
        searchInput.addEventListener('input', function() {
            clearTimeout(timeout);
            
            const query = this.value.trim();
            
            if (query.length < 2) {
                searchResults.style.display = 'none';
                return;
            }
            
            timeout = setTimeout(() => {
                performSearch(query);
            }, 300);
        });
    }
}

/**
 * Perform search (placeholder for AJAX search)
 */
async function performSearch(query) {
    // This would typically make an AJAX request
    console.log('Searching for:', query);
    
    // Example: Show mock results
    const results = document.getElementById('search-results');
    if (results) {
        results.innerHTML = `
            <div class="list-group">
                <a href="#" class="list-group-item list-group-item-action">
                    <div class="d-flex w-100 justify-content-between">
                        <h6 class="mb-1">${query} - Result 1</h6>
                        <small>10 results</small>
                    </div>
                    <p class="mb-1">Search results for "${query}"</p>
                </a>
            </div>
        `;
        results.style.display = 'block';
    }
}

/**
 * Initialize tooltips
 */
function initTooltips() {
    const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    tooltipTriggerList.forEach(tooltipTriggerEl => {
        new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * Initialize popovers
 */
function initPopovers() {
    const popoverTriggerList = document.querySelectorAll('[data-bs-toggle="popover"]');
    popoverTriggerList.forEach(popoverTriggerEl => {
        new bootstrap.Popover(popoverTriggerEl);
    });
}

/**
 * Initialize dropdowns
 */
function initDropdowns() {
    const dropdownList = document.querySelectorAll('.dropdown-menu');
    dropdownList.forEach(dropdown => {
        const bsDropdown = new bootstrap.Dropdown(dropdown);
    });
}

/**
 * Initialize all Bootstrap components
 */
function initBootstrapComponents() {
    initTooltips();
    initPopovers();
    initDropdowns();
}

/**
 * Handle form submission
 */
async function handleFormSubmit(formId, onSuccess, onError) {
    const form = document.getElementById(formId);
    if (!form) return;
    
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());
    
    try {
        // Show loading
        const submitBtn = form.querySelector('button[type="submit"]');
        const originalText = submitBtn ? submitBtn.innerHTML : '';
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Submitting...';
        
        // Simulate API call
        await new Promise(resolve => setTimeout(resolve, 1000));
        
        // Success
        if (onSuccess) {
            onSuccess(data);
        }
        
    } catch (error) {
        if (onError) {
            onError(error);
        } else {
            console.error('Form submission error:', error);
            showToast('An error occurred. Please try again.', 'danger');
        }
    } finally {
        // Reset button
        if (submitBtn) {
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalText;
        }
    }
}

/**
 * Initialize on page load
 */
function init() {
    initBootstrapComponents();
    initSearch();
}

// Export for module usage
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        initNavigation,
        initMobileMenu,
        initFormValidation,
        showToast,
        confirmDialog,
        formatDate,
        formatCurrency,
        debounce,
        throttle,
        showModal,
        hideModal,
        handleFormSubmit,
        init
    };
}
