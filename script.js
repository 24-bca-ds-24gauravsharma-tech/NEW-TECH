// Portfolio Website JavaScript

document.addEventListener('DOMContentLoaded', function() {
    
    // Mobile Menu Toggle
    initMobileMenu();
    
    // Smooth Scrolling for Navigation Links
    initSmoothScrolling();
    
    // Project Filtering (only on projects page)
    if (document.getElementById('projects-grid')) {
        initProjectFiltering();
    }
    
    // Form Handling
    initContactForm();
    
    // Navbar Scroll Effect
    initNavbarScrollEffect();
    
    // Animation on Scroll
    initScrollAnimations();
    
    // Typing Effect for Hero Title
    if (document.querySelector('.hero-title')) {
        initTypingEffect();
    }
    
    // Parallax Scrolling
    initParallaxScrolling();
    
    // 3D Project Card Effects - DISABLED
    // init3DCardEffects();
    
    // Enhanced Contact Form
    initEnhancedContactForm();
    
    // Real-time Data Updates
    initRealTimeData();
    
// Enhanced Buttons
    initEnhancedButtons();
    
    // Enhanced Navigation Links
    initEnhancedNavLinks();
});

// Mobile Menu Toggle Functionality with Enhanced Effects
function initMobileMenu() {
    const mobileMenu = document.getElementById('mobile-menu');
    const navMenu = document.querySelector('.nav-menu');
    
    if (mobileMenu && navMenu) {
        // Add ripple effect on click
        mobileMenu.addEventListener('click', function(e) {
            // Create ripple effect
            const ripple = document.createElement('div');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            
            ripple.style.cssText = `
                position: absolute;
                border-radius: 50%;
                background: rgba(198, 172, 143, 0.4);
                transform: scale(0);
                animation: menuRipple 0.4s ease-out;
                left: ${e.clientX - rect.left - size / 2}px;
                top: ${e.clientY - rect.top - size / 2}px;
                width: ${size}px;
                height: ${size}px;
                pointer-events: none;
                z-index: 10;
            `;
            
            this.appendChild(ripple);
            setTimeout(() => {
                if (ripple.parentNode) {
                    ripple.parentNode.removeChild(ripple);
                }
            }, 400);
            
            // Add click animation
            this.style.transform = 'scale(0.9)';
            setTimeout(() => {
                this.style.transform = '';
            }, 150);
            
            // Toggle menu
            mobileMenu.classList.toggle('active');
            navMenu.classList.toggle('active');
        });
        
        // Close menu when clicking on nav links
        const navLinks = document.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                mobileMenu.classList.remove('active');
                navMenu.classList.remove('active');
            });
        });
        
        // Close menu when clicking outside
        document.addEventListener('click', function(event) {
            const isClickInsideNav = navMenu.contains(event.target) || mobileMenu.contains(event.target);
            if (!isClickInsideNav && navMenu.classList.contains('active')) {
                mobileMenu.classList.remove('active');
                navMenu.classList.remove('active');
            }
        });
    }
    
    // Add menu ripple animation
    if (!document.getElementById('menu-ripple-animation')) {
        const style = document.createElement('style');
        style.id = 'menu-ripple-animation';
        style.textContent = `
            @keyframes menuRipple {
                to {
                    transform: scale(2);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    }
}

// Smooth Scrolling for Navigation Links
function initSmoothScrolling() {
    const navLinks = document.querySelectorAll('a[href^="#"]');
    
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            
            // Skip if it's just "#"
            if (href === '#') return;
            
            e.preventDefault();
            
            const target = document.querySelector(href);
            if (target) {
                const headerOffset = 80; // Account for fixed navbar
                const elementPosition = target.getBoundingClientRect().top;
                const offsetPosition = elementPosition + window.pageYOffset - headerOffset;
                
                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
}

// Project Filtering Functionality
function initProjectFiltering() {
    const filterButtons = document.querySelectorAll('.filter-btn');
    const projectItems = document.querySelectorAll('.project-item');
    const projectsGrid = document.getElementById('projects-grid');
    
    filterButtons.forEach(button => {
        button.addEventListener('click', function() {
            const filter = this.getAttribute('data-filter');
            
            // Update active button
            filterButtons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');
            
            // Add loading state
            projectsGrid.classList.add('loading');
            
            // Filter projects with animation
            setTimeout(() => {
                projectItems.forEach(item => {
                    const category = item.getAttribute('data-category');
                    
                    if (filter === 'all' || category === filter) {
                        item.style.display = 'block';
                        item.classList.remove('hidden');
                        item.classList.add('fade-in');
                        
                        setTimeout(() => {
                            item.classList.remove('fade-in');
                        }, 300);
                    } else {
                        item.classList.add('fade-out');
                        
                        setTimeout(() => {
                            item.style.display = 'none';
                            item.classList.add('hidden');
                            item.classList.remove('fade-out');
                        }, 300);
                    }
                });
                
                // Remove loading state
                setTimeout(() => {
                    projectsGrid.classList.remove('loading');
                }, 300);
            }, 150);
        });
    });
}

// Contact Form Handling
function initContactForm() {
    const contactForm = document.querySelector('.contact-form form');
    
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Get form data
            const formData = new FormData(this);
            const name = formData.get('name');
            const email = formData.get('email');
            const message = formData.get('message');
            
            // Basic validation
            if (!name || !email || !message) {
                showNotification('Please fill in all fields.', 'error');
                return;
            }
            
            // Email validation
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(email)) {
                showNotification('Please enter a valid email address.', 'error');
                return;
            }
            
            // Simulate form submission
            const submitButton = this.querySelector('button[type="submit"]');
            const originalText = submitButton.innerHTML;
            
            submitButton.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
            submitButton.disabled = true;
            
            setTimeout(() => {
                showNotification('Thank you! Your message has been sent successfully.', 'success');
                this.reset();
                submitButton.innerHTML = originalText;
                submitButton.disabled = false;
            }, 2000);
        });
    }
}

// Show Notification
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <div class="notification-content">
            <i class="fas ${type === 'success' ? 'fa-check-circle' : type === 'error' ? 'fa-exclamation-circle' : 'fa-info-circle'}"></i>
            <span>${message}</span>
        </div>
    `;
    
    // Add notification styles
    notification.style.cssText = `
        position: fixed;
        top: 100px;
        right: 20px;
        background: ${type === 'success' ? 'var(--primary-color)' : type === 'error' ? 'var(--accent-color)' : 'var(--secondary-color)'};
        color: var(--bg-primary);
        padding: 1rem 1.5rem;
        border-radius: var(--radius-lg);
        box-shadow: 0 10px 30px var(--shadow-color);
        z-index: 9999;
        transform: translateX(400px);
        transition: transform 0.3s ease;
        max-width: 300px;
    `;
    
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Auto remove
    setTimeout(() => {
        notification.style.transform = 'translateX(400px)';
        setTimeout(() => {
            if (document.body.contains(notification)) {
                document.body.removeChild(notification);
            }
        }, 300);
    }, 4000);
}

// Navbar Scroll Effect
function initNavbarScrollEffect() {
    const navbar = document.querySelector('.navbar');
    let lastScrollTop = 0;
    
    window.addEventListener('scroll', function() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        
        if (scrollTop > 100) {
            navbar.style.background = 'rgba(10, 10, 15, 0.98)';
            navbar.style.backdropFilter = 'blur(30px)';
        } else {
            navbar.style.background = 'rgba(10, 10, 15, 0.95)';
            navbar.style.backdropFilter = 'blur(20px)';
        }
        
        // Hide/show navbar on scroll
        if (scrollTop > lastScrollTop && scrollTop > 200) {
            // Scrolling down
            navbar.style.transform = 'translateY(-100%)';
        } else {
            // Scrolling up
            navbar.style.transform = 'translateY(0)';
        }
        
        lastScrollTop = scrollTop;
    });
}

// Animation on Scroll
function initScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
            }
        });
    }, observerOptions);
    
    // Observe elements for animation
    const animateElements = document.querySelectorAll('.project-card, .skill-category, .about-content, .contact-item');
    animateElements.forEach(el => {
        el.classList.add('animate-element');
        observer.observe(el);
    });
    
    // Add CSS for animations if not already present
    if (!document.getElementById('scroll-animations')) {
        const style = document.createElement('style');
        style.id = 'scroll-animations';
        style.textContent = `
            .animate-element {
                opacity: 0;
                transform: translateY(30px);
                transition: opacity 0.6s ease, transform 0.6s ease;
            }
            
            .animate-element.animate-in {
                opacity: 1;
                transform: translateY(0);
            }
            
            .animate-element:nth-child(1) { transition-delay: 0.1s; }
            .animate-element:nth-child(2) { transition-delay: 0.2s; }
            .animate-element:nth-child(3) { transition-delay: 0.3s; }
            .animate-element:nth-child(4) { transition-delay: 0.4s; }
            .animate-element:nth-child(5) { transition-delay: 0.5s; }
            .animate-element:nth-child(6) { transition-delay: 0.6s; }
        `;
        document.head.appendChild(style);
    }
}

// Typing Effect for Hero Title
function initTypingEffect() {
    const heroTitle = document.querySelector('.hero-title');
    if (!heroTitle) return;
    
    const text = heroTitle.textContent;
    const highlightText = "Gaurav";
    
    // Clear the original content
    heroTitle.innerHTML = '';
    
    // Create the typing container
    const typingContainer = document.createElement('span');
    heroTitle.appendChild(typingContainer);
    
    let index = 0;
    
    function typeText() {
        if (index < text.length) {
            const char = text.charAt(index);
            
            // Check if we're starting the highlight word
            if (text.substr(index, highlightText.length) === highlightText) {
                // Add the entire highlighted word at once
                const highlightSpan = document.createElement('span');
                highlightSpan.className = 'highlight';
                highlightSpan.textContent = highlightText;
                typingContainer.appendChild(highlightSpan);
                index += highlightText.length;
            } else {
                // Add regular character
                typingContainer.appendChild(document.createTextNode(char));
                index++;
            }
            
            setTimeout(typeText, 50);
        } else {
            // Add blinking cursor
            const cursor = document.createElement('span');
            cursor.className = 'typing-cursor';
            cursor.style.cssText = `
                border-right: 2px solid var(--primary-color);
                animation: blink 1s infinite;
                margin-left: 2px;
            `;
            typingContainer.appendChild(cursor);
            
            // Add blink animation
            if (!document.getElementById('typing-animation')) {
                const style = document.createElement('style');
                style.id = 'typing-animation';
                style.textContent = `
                    @keyframes blink {
                        0%, 50% { opacity: 1; }
                        51%, 100% { opacity: 0; }
                    }
                `;
                document.head.appendChild(style);
            }
            
            // Remove cursor after 3 seconds
            setTimeout(() => {
                if (cursor.parentNode) {
                    cursor.parentNode.removeChild(cursor);
                }
            }, 3000);
        }
    }
    
    // Start typing effect after a short delay
    setTimeout(typeText, 500);
}

// Add floating icons animation enhancement
function enhanceFloatingIcons() {
    const floatingIcons = document.querySelectorAll('.floating-icon');
    
    floatingIcons.forEach((icon, index) => {
        // Add mouse interaction
        icon.addEventListener('mouseenter', function() {
            this.style.animationPlayState = 'paused';
            this.style.transform = 'scale(1.2) translateY(-10px)';
        });
        
        icon.addEventListener('mouseleave', function() {
            this.style.animationPlayState = 'running';
            this.style.transform = '';
        });
        
        // Add click interaction
        icon.addEventListener('click', function() {
            this.style.animation = 'none';
            setTimeout(() => {
                this.style.animation = '';
            }, 100);
            
            // Create ripple effect
            const ripple = document.createElement('div');
            ripple.style.cssText = `
                position: absolute;
                width: 100px;
                height: 100px;
                border-radius: 50%;
                background: rgba(198, 172, 143, 0.3);
                transform: scale(0);
                animation: ripple 0.6s ease-out;
                pointer-events: none;
                top: 50%;
                left: 50%;
                margin-top: -50px;
                margin-left: -50px;
            `;
            
            this.appendChild(ripple);
            
            setTimeout(() => {
                if (ripple.parentNode) {
                    ripple.parentNode.removeChild(ripple);
                }
            }, 600);
        });
    });
    
    // Add ripple animation
    if (!document.getElementById('ripple-animation')) {
        const style = document.createElement('style');
        style.id = 'ripple-animation';
        style.textContent = `
            @keyframes ripple {
                to {
                    transform: scale(2);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    }
}

// Initialize floating icons enhancement
document.addEventListener('DOMContentLoaded', function() {
    setTimeout(enhanceFloatingIcons, 1000);
});

// Add scroll to top functionality
function initScrollToTop() {
    // Create scroll to top button
    const scrollToTopBtn = document.createElement('button');
    scrollToTopBtn.innerHTML = '<i class="fas fa-arrow-up"></i>';
    scrollToTopBtn.className = 'scroll-to-top';
    scrollToTopBtn.style.cssText = `
        position: fixed;
        bottom: 30px;
        right: 30px;
        width: 56px;
        height: 56px;
        border-radius: 50%;
        background: rgba(34, 51, 59, 0.15);
        backdrop-filter: blur(20px) saturate(1.4);
        -webkit-backdrop-filter: blur(20px) saturate(1.4);
        border: 2px solid rgba(198, 172, 143, 0.3);
        color: var(--primary-color);
        cursor: pointer;
        font-size: 18px;
        z-index: 1000;
        opacity: 0;
        visibility: hidden;
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        box-shadow: 0 8px 32px rgba(10, 9, 8, 0.4);
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
    `;
    
    // Add pseudo-element for enhanced effect
    scrollToTopBtn.innerHTML = '<i class="fas fa-arrow-up"></i><div class="btn-bg"></div>';
    const btnBg = scrollToTopBtn.querySelector('.btn-bg');
    btnBg.style.cssText = `
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: var(--gradient-primary);
        border-radius: 50%;
        transform: scale(0);
        transition: transform 0.3s ease;
        z-index: -1;
    `;
    
    document.body.appendChild(scrollToTopBtn);
    
    // Show/hide button based on scroll position
    window.addEventListener('scroll', function() {
        if (window.pageYOffset > 300) {
            scrollToTopBtn.style.opacity = '1';
            scrollToTopBtn.style.visibility = 'visible';
        } else {
            scrollToTopBtn.style.opacity = '0';
            scrollToTopBtn.style.visibility = 'hidden';
        }
    });
    
    // Scroll to top functionality with enhanced click effect
    scrollToTopBtn.addEventListener('click', function(e) {
        // Ripple effect
        const ripple = document.createElement('div');
        const rect = this.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        
        ripple.style.cssText = `
            position: absolute;
            border-radius: 50%;
            background: rgba(198, 172, 143, 0.6);
            transform: scale(0);
            animation: ripple 0.6s ease-out;
            left: ${e.clientX - rect.left - size / 2}px;
            top: ${e.clientY - rect.top - size / 2}px;
            width: ${size}px;
            height: ${size}px;
            pointer-events: none;
        `;
        
        this.appendChild(ripple);
        setTimeout(() => {
            if (ripple.parentNode) {
                ripple.parentNode.removeChild(ripple);
            }
        }, 600);
        
        // Click animation
        this.style.transform = 'scale(0.95) translateY(-2px)';
        setTimeout(() => {
            this.style.transform = 'scale(1.1) translateY(-3px)';
        }, 150);
        
        // Smooth scroll
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
    
    // Add enhanced hover and click effects
    scrollToTopBtn.addEventListener('mouseenter', function() {
        this.style.transform = 'scale(1.1) translateY(-3px)';
        this.style.boxShadow = '0 15px 40px rgba(198, 172, 143, 0.4)';
        this.style.borderColor = 'rgba(198, 172, 143, 0.6)';
        btnBg.style.transform = 'scale(1)';
        this.querySelector('i').style.transform = 'scale(1.1)';
    });
    
    scrollToTopBtn.addEventListener('mouseleave', function() {
        this.style.transform = 'scale(1) translateY(0)';
        this.style.boxShadow = '0 8px 32px rgba(10, 9, 8, 0.4)';
        this.style.borderColor = 'rgba(198, 172, 143, 0.3)';
        btnBg.style.transform = 'scale(0)';
        this.querySelector('i').style.transform = 'scale(1)';
    });
}

// Initialize scroll to top
document.addEventListener('DOMContentLoaded', function() {
    initScrollToTop();
});

// Performance optimization: Throttle scroll events
function throttle(func, wait) {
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

// Parallax Scrolling Effects
function initParallaxScrolling() {
    const parallaxLayers = document.querySelectorAll('.parallax-layer');
    const parallaxElements = document.querySelectorAll('.parallax-element');
    
    function updateParallax() {
        const scrolled = window.pageYOffset;
        const rate = scrolled * -0.5;
        
        // Update parallax background layers
        parallaxLayers.forEach((layer, index) => {
            const speed = (index + 1) * 0.3;
            const yPos = -(scrolled * speed);
            layer.style.transform = `translate3d(0, ${yPos}px, 0)`;
        });
        
        // Update parallax elements
        parallaxElements.forEach((element, index) => {
            const speed = 0.1 + (index * 0.05);
            const yPos = scrolled * speed;
            element.style.transform = `translateY(${yPos}px)`;
        });
    }
    
    // Throttled scroll event
    window.addEventListener('scroll', throttle(updateParallax, 16));
}

// 3D Card Effects - DISABLED
function init3DCardEffects() {
    // 3D card effects have been disabled
    // const projectCards = document.querySelectorAll('.project-card');
    
    // Reset any existing transforms on project cards
    const projectCards = document.querySelectorAll('.project-card');
    projectCards.forEach(card => {
        card.style.transform = 'none';
        card.style.transformStyle = 'flat';
    });
}

// Enhanced Contact Form with File Upload
function initEnhancedContactForm() {
    const form = document.getElementById('contact-form');
    const fileInput = document.getElementById('files');
    const fileList = document.getElementById('file-list');
    const fileUploadArea = document.querySelector('.file-upload-area');
    const messageTextarea = document.getElementById('message');
    const charCount = document.getElementById('char-count');
    
    let uploadedFiles = [];
    
    // Character counter for message
    if (messageTextarea && charCount) {
        messageTextarea.addEventListener('input', function() {
            const count = this.value.length;
            charCount.textContent = count;
            
            if (count > 1000) {
                charCount.style.color = '#ff6b35';
            } else if (count > 800) {
                charCount.style.color = '#ff9500';
            } else {
                charCount.style.color = 'var(--text-muted)';
            }
        });
    }
    
    // File upload drag and drop
    if (fileUploadArea) {
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            fileUploadArea.addEventListener(eventName, preventDefaults, false);
        });
        
        ['dragenter', 'dragover'].forEach(eventName => {
            fileUploadArea.addEventListener(eventName, highlight, false);
        });
        
        ['dragleave', 'drop'].forEach(eventName => {
            fileUploadArea.addEventListener(eventName, unhighlight, false);
        });
        
        fileUploadArea.addEventListener('drop', handleDrop, false);
    }
    
    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }
    
    function highlight(e) {
        fileUploadArea.classList.add('dragover');
    }
    
    function unhighlight(e) {
        fileUploadArea.classList.remove('dragover');
    }
    
    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    }
    
    // File input change
    if (fileInput) {
        fileInput.addEventListener('change', function(e) {
            handleFiles(e.target.files);
        });
    }
    
    function handleFiles(files) {
        [...files].forEach(processFile);
    }
    
    function processFile(file) {
        // Validate file size (10MB limit)
        if (file.size > 10 * 1024 * 1024) {
            showNotification('File size must be less than 10MB', 'error');
            return;
        }
        
        // Add to uploaded files array
        uploadedFiles.push(file);
        
        // Create file item element
        const fileItem = createFileItem(file);
        fileList.appendChild(fileItem);
        
        // Show success message
        showNotification(`${file.name} added successfully!`, 'success');
    }
    
    function createFileItem(file) {
        const fileItem = document.createElement('div');
        fileItem.className = 'file-item';
        
        const fileIcon = getFileIcon(file.type);
        const fileSize = formatFileSize(file.size);
        
        fileItem.innerHTML = `
            <div class="file-info">
                <i class="${fileIcon} file-icon"></i>
                <div class="file-details">
                    <div class="file-name">${file.name}</div>
                    <div class="file-size">${fileSize}</div>
                </div>
            </div>
            <button type="button" class="file-remove" onclick="removeFile('${file.name}', this)">
                <i class="fas fa-times"></i>
            </button>
        `;
        
        return fileItem;
    }
    
    function getFileIcon(mimeType) {
        if (mimeType.includes('pdf')) return 'fas fa-file-pdf';
        if (mimeType.includes('word') || mimeType.includes('document')) return 'fas fa-file-word';
        if (mimeType.includes('text')) return 'fas fa-file-alt';
        if (mimeType.includes('image')) return 'fas fa-file-image';
        if (mimeType.includes('zip') || mimeType.includes('compressed')) return 'fas fa-file-archive';
        return 'fas fa-file';
    }
    
    function formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    }
    
    // Global function to remove files
    window.removeFile = function(fileName, button) {
        // Remove from uploadedFiles array
        uploadedFiles = uploadedFiles.filter(file => file.name !== fileName);
        
        // Remove from DOM
        button.closest('.file-item').remove();
        
        showNotification(`${fileName} removed`, 'info');
    };
    
    // Enhanced form submission
    if (form) {
        form.addEventListener('submit', handleFormSubmit);
    }
    
    function handleFormSubmit(e) {
        e.preventDefault();
        
        const submitButton = form.querySelector('button[type="submit"]');
        const formData = new FormData(form);
        
        // Add uploaded files to form data
        uploadedFiles.forEach(file => {
            formData.append('attachments[]', file);
        });
        
        // Show loading state
        submitButton.classList.add('loading');
        submitButton.disabled = true;
        
        // Simulate form submission
        setTimeout(() => {
            showNotification('Message sent successfully! I\'ll get back to you soon.', 'success');
            
            // Reset form
            form.reset();
            uploadedFiles = [];
            fileList.innerHTML = '';
            charCount.textContent = '0';
            
            // Remove loading state
            submitButton.classList.remove('loading');
            submitButton.disabled = false;
        }, 2500);
    }
}

// Real-time Data Updates
function initRealTimeData() {
    // Simulate GitHub data
    updateGitHubData();
    
    // Simulate learning progress updates
    updateLearningProgress();
    
    // Simulate project status updates
    updateProjectStatus();
    
    // Update coding activity chart
    animateCodingChart();
    
    // Set up periodic updates
    setInterval(updateGitHubData, 30000); // Every 30 seconds
    setInterval(updateLearningProgress, 60000); // Every minute
    setInterval(updateProjectStatus, 45000); // Every 45 seconds
}

function updateGitHubData() {
    // Simulate API call to GitHub
    setTimeout(() => {
        const commitsElement = document.getElementById('github-commits');
        const reposElement = document.getElementById('github-repos');
        const recentActivity = document.getElementById('github-recent');
        
        if (commitsElement) {
            const commits = Math.floor(Math.random() * 15) + 10;
            animateNumber(commitsElement, commits);
        }
        
        if (reposElement) {
            const repos = Math.floor(Math.random() * 5) + 25;
            animateNumber(reposElement, repos);
        }
        
        if (recentActivity) {
            recentActivity.innerHTML = `
                <div class="activity-item">
                    <i class="fas fa-code"></i> Pushed to smart-iot-dashboard
                    <span style="float: right; color: var(--text-muted);">2 min ago</span>
                </div>
                <div class="activity-item">
                    <i class="fas fa-git-alt"></i> Created new branch feature/auth
                    <span style="float: right; color: var(--text-muted);">15 min ago</span>
                </div>
                <div class="activity-item">
                    <i class="fas fa-star"></i> Starred awesome-iot-projects
                    <span style="float: right; color: var(--text-muted);">1 hour ago</span>
                </div>
            `;
        }
    }, 1000);
}

function updateLearningProgress() {
    const progressBars = {
        'k8s-progress': { min: 75, max: 85 },
        'ml-progress': { min: 45, max: 55 },
        'cyber-progress': { min: 90, max: 95 }
    };
    
    Object.entries(progressBars).forEach(([id, range]) => {
        const element = document.getElementById(id);
        const progressFill = element?.closest('.progress-item')?.querySelector('.progress-fill');
        
        if (element && progressFill) {
            const newProgress = Math.floor(Math.random() * (range.max - range.min + 1)) + range.min;
            element.textContent = `${newProgress}%`;
            progressFill.style.width = `${newProgress}%`;
        }
    });
}

function updateProjectStatus() {
    const statuses = ['Building', 'Testing', 'Deploying', 'Planning'];
    const statusElements = document.querySelectorAll('.project-status-badge');
    
    statusElements.forEach((element, index) => {
        if (Math.random() > 0.8) { // 20% chance to update
            const currentStatus = element.textContent;
            const newStatus = statuses[Math.floor(Math.random() * statuses.length)];
            
            if (currentStatus !== newStatus) {
                element.textContent = newStatus;
                element.className = `project-status-badge ${newStatus.toLowerCase()}`;
                
                // Add update animation
                element.style.animation = 'none';
                setTimeout(() => {
                    element.style.animation = 'pulse 0.5s ease';
                }, 10);
            }
        }
    });
    
    // Update deployment time
    const deployTime = document.querySelector('.deploy-item span');
    if (deployTime && Math.random() > 0.9) {
        const times = ['Just now', '5 min ago', '15 min ago', '1 hour ago', '2 hours ago'];
        deployTime.textContent = `Last Deploy: ${times[Math.floor(Math.random() * times.length)]}`;
    }
}

function animateCodingChart() {
    const chartBars = document.querySelectorAll('.chart-bar');
    
    chartBars.forEach((bar, index) => {
        setTimeout(() => {
            const height = Math.floor(Math.random() * 60) + 40;
            bar.style.height = `${height}%`;
        }, index * 100);
    });
    
    // Update coding stats
    setTimeout(() => {
        const hoursToday = document.getElementById('hours-today');
        const hoursWeek = document.getElementById('hours-week');
        const streak = document.getElementById('streak');
        
        if (hoursToday) {
            const hours = (Math.random() * 4 + 4).toFixed(1);
            hoursToday.textContent = `${hours}h`;
        }
        
        if (hoursWeek) {
            const hours = Math.floor(Math.random() * 20) + 35;
            hoursWeek.textContent = `${hours}h`;
        }
        
        if (streak) {
            const days = Math.floor(Math.random() * 10) + 10;
            streak.textContent = days;
        }
    }, 800);
}

function animateNumber(element, targetNumber) {
    const currentNumber = parseInt(element.textContent) || 0;
    const increment = (targetNumber - currentNumber) / 20;
    let current = currentNumber;
    
    const animation = setInterval(() => {
        current += increment;
        element.textContent = Math.floor(current);
        
        if ((increment > 0 && current >= targetNumber) || 
            (increment < 0 && current <= targetNumber)) {
            element.textContent = targetNumber;
            clearInterval(animation);
        }
    }, 50);
}

// Enhanced Buttons Functionality
function initEnhancedButtons() {
    const enhancedButtons = document.querySelectorAll('.enhanced-btn');
    
    enhancedButtons.forEach(button => {
        // Add ripple effect on click
        button.addEventListener('click', function(e) {
            createRipple(e, this);
            
            // Add loading state for navigation
            if (this.href && this.href.includes('projects.html')) {
                e.preventDefault();
                this.classList.add('loading');
                
                setTimeout(() => {
                    window.location.href = this.href;
                }, 800);
            }
        });
        
        // Add magnetic effect
        button.addEventListener('mousemove', function(e) {
            const rect = this.getBoundingClientRect();
            const x = e.clientX - rect.left - rect.width / 2;
            const y = e.clientY - rect.top - rect.height / 2;
            
            const magnetStrength = 0.1;
            this.style.transform = `translateY(-4px) scale(1.05) translate(${x * magnetStrength}px, ${y * magnetStrength}px)`;
        });
        
        button.addEventListener('mouseleave', function() {
            this.style.transform = '';
        });
        
        // Add 3D tilt effect
        button.addEventListener('mouseenter', function() {
            this.style.transformStyle = 'preserve-3d';
        });
        
        // Add sound feedback (if audio context is available)
        button.addEventListener('mouseenter', function() {
            playButtonSound('hover');
        });
        
        button.addEventListener('click', function() {
            playButtonSound('click');
        });
    });
    
    // Add keyboard navigation enhancements
    enhancedButtons.forEach(button => {
        button.addEventListener('keydown', function(e) {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                this.click();
            }
        });
        
        button.addEventListener('focus', function() {
            this.style.outline = `2px solid var(--primary-color)`;
            this.style.outlineOffset = '2px';
        });
        
        button.addEventListener('blur', function() {
            this.style.outline = 'none';
        });
    });
}

// Create ripple effect
function createRipple(event, button) {
    const ripple = button.querySelector('.btn-ripple');
    const rect = button.getBoundingClientRect();
    const size = Math.max(rect.width, rect.height);
    const x = event.clientX - rect.left - size / 2;
    const y = event.clientY - rect.top - size / 2;
    
    // Remove existing ripple
    const existingRipple = ripple.querySelector('.ripple-circle');
    if (existingRipple) {
        existingRipple.remove();
    }
    
    // Create new ripple
    const rippleCircle = document.createElement('div');
    rippleCircle.className = 'ripple-circle';
    rippleCircle.style.cssText = `
        position: absolute;
        width: ${size}px;
        height: ${size}px;
        left: ${x}px;
        top: ${y}px;
        background: rgba(255, 255, 255, 0.3);
        border-radius: 50%;
        transform: scale(0);
        animation: ripple-expand 0.6s ease-out;
        pointer-events: none;
    `;
    
    ripple.appendChild(rippleCircle);
    
    // Remove ripple after animation
    setTimeout(() => {
        rippleCircle.remove();
    }, 600);
}

// Simple sound feedback (optional)
function playButtonSound(type) {
    if (typeof AudioContext !== 'undefined' || typeof webkitAudioContext !== 'undefined') {
        try {
            const audioContext = new (AudioContext || webkitAudioContext)();
            const oscillator = audioContext.createOscillator();
            const gainNode = audioContext.createGain();
            
            oscillator.connect(gainNode);
            gainNode.connect(audioContext.destination);
            
            if (type === 'hover') {
                oscillator.frequency.setValueAtTime(800, audioContext.currentTime);
                gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
                gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.1);
            } else if (type === 'click') {
                oscillator.frequency.setValueAtTime(1000, audioContext.currentTime);
                oscillator.frequency.setValueAtTime(600, audioContext.currentTime + 0.1);
                gainNode.gain.setValueAtTime(0.2, audioContext.currentTime);
                gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.15);
            }
            
            oscillator.start();
            oscillator.stop(audioContext.currentTime + (type === 'hover' ? 0.1 : 0.15));
        } catch (e) {
            // Ignore audio errors
        }
    }
}

// Add ripple animation CSS if not present
if (!document.getElementById('ripple-animations')) {
    const style = document.createElement('style');
    style.id = 'ripple-animations';
    style.textContent = `
        @keyframes ripple-expand {
            0% {
                transform: scale(0);
                opacity: 0.8;
            }
            100% {
                transform: scale(2);
                opacity: 0;
            }
        }
        
        .enhanced-btn:focus {
            outline: 2px solid var(--primary-color) !important;
            outline-offset: 2px !important;
        }
    `;
    document.head.appendChild(style);
}

// Apply throttling to scroll events
window.addEventListener('scroll', throttle(function() {
    // This helps prevent excessive scroll event firing
}, 16)); // ~60fps
