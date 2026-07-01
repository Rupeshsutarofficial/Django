document.addEventListener('DOMContentLoaded', () => {
    // ==========================================
    // PORTFOLIO FILTERING
    // ==========================================
    const filterButtons = document.querySelectorAll('.filter-btn');
    const portfolioItems = document.querySelectorAll('.portfolio-item');

    if (filterButtons.length > 0 && portfolioItems.length > 0) {
        filterButtons.forEach(button => {
            button.addEventListener('click', () => {
                // Remove active class from all buttons
                filterButtons.forEach(btn => btn.classList.remove('active'));
                // Add active class to clicked button
                button.classList.add('active');

                const filterValue = button.getAttribute('data-filter');

                portfolioItems.forEach(item => {
                    const itemCategory = item.getAttribute('data-category');
                    
                    if (filterValue === 'all' || itemCategory === filterValue) {
                        item.style.display = 'block';
                        // Add fade-in transition
                        setTimeout(() => {
                            item.style.opacity = '1';
                            item.style.transform = 'scale(1)';
                        }, 50);
                    } else {
                        item.style.opacity = '0';
                        item.style.transform = 'scale(0.95)';
                        // Wait for transition before hiding
                        setTimeout(() => {
                            item.style.display = 'none';
                        }, 300);
                    }
                });
            });
        });
    }

    // ==========================================
    // CONTACT FORM AJAX SUBMISSION
    // ==========================================
    const contactForm = document.getElementById('contact-form');
    const formResponse = document.getElementById('form-response');

    if (contactForm) {
        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            // Clear previous response messages
            if (formResponse) {
                formResponse.innerHTML = '';
                formResponse.style.display = 'none';
            }

            const formData = new FormData(contactForm);
            const submitBtn = contactForm.querySelector('button[type="submit"]');
            const originalBtnText = submitBtn ? submitBtn.innerHTML : 'Send Message';

            // Show loading state
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
            }

            try {
                const response = await fetch(contactForm.action, {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest'
                    }
                });

                const data = await response.json();

                if (formResponse) {
                    formResponse.style.display = 'flex';
                    if (response.ok && data.success) {
                        formResponse.className = 'alert alert-success';
                        formResponse.innerHTML = `<i class="fas fa-check-circle"></i> <span>${data.message}</span>`;
                        contactForm.reset();
                    } else {
                        formResponse.className = 'alert alert-error';
                        let errorMsg = 'An error occurred. Please try again.';
                        if (data.errors) {
                            errorMsg = Object.values(data.errors).join('<br>');
                        }
                        formResponse.innerHTML = `<i class="fas fa-exclamation-circle"></i> <span>${errorMsg}</span>`;
                    }
                }
            } catch (error) {
                console.error('Error submitting form:', error);
                if (formResponse) {
                    formResponse.style.display = 'flex';
                    formResponse.className = 'alert alert-error';
                    formResponse.innerHTML = '<i class="fas fa-exclamation-circle"></i> <span>Network error. Please try again later.</span>';
                }
            } finally {
                // Restore button state
                if (submitBtn) {
                    submitBtn.disabled = false;
                    submitBtn.innerHTML = originalBtnText;
                }
            }
        });
    }
});
