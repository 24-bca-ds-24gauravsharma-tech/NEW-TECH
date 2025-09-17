// Portfolio Admin Panel JavaScript

class AdminPanel {
    constructor() {
        this.currentUser = null;
        this.portfolioData = this.loadPortfolioData();
        this.currentEditingProject = null;
        
        this.init();
    }
    
    init() {
        this.bindEvents();
        this.checkAuthStatus();
        this.loadProjects();
        this.loadSkills();
        this.updateDashboardStats();
    }
    
    // Authentication System
    async checkAuthStatus() {
        const authToken = localStorage.getItem('admin_token');
        
        if (authToken && window.apiClient) {
            try {
                // Verify token with backend
                const response = await window.apiClient.verifyToken();
                
                if (response && response.valid) {
                    this.currentUser = window.apiClient.getStoredAdmin();
                    this.showDashboard();
                    return;
                }
            } catch (error) {
                console.error('Token verification failed:', error);
                // Clear invalid token
                window.apiClient.logout();
            }
        }
        
        this.showLogin();
    }
    
    async login(username, password) {
        try {
            // Show loading state
            const loginBtn = document.querySelector('#login-form button[type="submit"]');
            const originalText = loginBtn.innerHTML;
            loginBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Logging in...';
            loginBtn.disabled = true;
            
            // Use backend API for authentication
            const response = await window.apiClient.adminLogin(username, password);
            
            if (response && response.token) {
                this.currentUser = response.admin;
                this.showNotification('Login successful!', 'success');
                this.showDashboard();
                return true;
            } else {
                this.showNotification('Login failed. Please try again.', 'error');
                return false;
            }
        } catch (error) {
            console.error('Login error:', error);
            this.showNotification(error.message || 'Login failed. Please check your credentials.', 'error');
            return false;
        } finally {
            // Reset button state
            const loginBtn = document.querySelector('#login-form button[type="submit"]');
            if (loginBtn) {
                loginBtn.innerHTML = `
                    <span class="btn-content">
                        <i class="fas fa-sign-in-alt"></i>
                        <span class="btn-text">Login</span>
                    </span>
                    <div class="btn-ripple"></div>
                    <div class="btn-glow"></div>
                `;
                loginBtn.disabled = false;
            }
        }
    }
    
    logout() {
        // Use API client logout
        if (window.apiClient) {
            window.apiClient.logout();
        }
        this.currentUser = null;
        this.showLogin();
        this.showNotification('Logged out successfully', 'success');
    }
    
    showLogin() {
        document.getElementById('login-screen').style.display = 'flex';
        document.getElementById('admin-dashboard').style.display = 'none';
    }
    
    showDashboard() {
        document.getElementById('login-screen').style.display = 'none';
        document.getElementById('admin-dashboard').style.display = 'flex';
    }
    
    // Data Management
    loadPortfolioData() {
        const defaultData = {
            profile: {
                fullName: 'Gaurav',
                title: 'IoT Specialist | Robotics Engineer | Cybersecurity Expert',
                bio: 'Passionate about creating innovative solutions in Internet of Things, building intelligent robotic systems, and securing digital infrastructures.',
                email: 'gaurav@example.com',
                phone: '+1 (555) 123-4567',
                location: 'Tech City, TC',
                linkedin: 'https://linkedin.com/in/gaurav',
                github: 'https://github.com/gaurav',
                resume: 'https://example.com/resume.pdf'
            },
            projects: [
                {
                    id: 1,
                    name: 'Smart Home Automation System',
                    category: 'iot',
                    description: 'Comprehensive IoT-based home automation with voice control, mobile app integration, and AI-powered energy optimization.',
                    github: 'https://github.com/gaurav/smart-home',
                    demo: 'https://smarthome-demo.gaurav.dev',
                    technologies: ['Arduino', 'ESP32', 'MQTT', 'React Native', 'Firebase']
                },
                {
                    id: 2,
                    name: 'Smart Agriculture Monitoring',
                    category: 'iot',
                    description: 'IoT-powered agricultural monitoring system with soil moisture, temperature, and humidity sensors for optimized crop management.',
                    github: 'https://github.com/gaurav/smart-agriculture',
                    demo: 'https://agri-monitor.gaurav.dev',
                    technologies: ['Raspberry Pi', 'LoRaWAN', 'Python', 'InfluxDB', 'Grafana']
                },
                {
                    id: 3,
                    name: 'Autonomous Delivery Robot',
                    category: 'robotics',
                    description: 'Self-navigating delivery robot with computer vision, obstacle avoidance, and GPS-based routing capabilities.',
                    github: 'https://github.com/gaurav/delivery-robot',
                    demo: 'https://robot-demo.gaurav.dev',
                    technologies: ['ROS', 'OpenCV', 'Python', 'LIDAR', 'GPS']
                },
                {
                    id: 4,
                    name: 'Network Security Scanner',
                    category: 'cybersecurity',
                    description: 'Advanced network vulnerability scanner with automated reporting and remediation suggestions.',
                    github: 'https://github.com/gaurav/security-scanner',
                    demo: 'https://scanner-demo.gaurav.dev',
                    technologies: ['Python', 'Nmap', 'Metasploit', 'Django', 'PostgreSQL']
                },
                {
                    id: 5,
                    name: 'Industrial IoT Monitoring',
                    category: 'iot',
                    description: 'Real-time monitoring system for industrial equipment with predictive maintenance algorithms.',
                    github: 'https://github.com/gaurav/industrial-iot',
                    demo: 'https://industrial.gaurav.dev',
                    technologies: ['Node.js', 'InfluxDB', 'Docker', 'Kubernetes', 'TensorFlow']
                },
                {
                    id: 6,
                    name: 'Blockchain Security Audit Tool',
                    category: 'cybersecurity',
                    description: 'Comprehensive smart contract security analysis tool with vulnerability detection and reporting.',
                    github: 'https://github.com/gaurav/blockchain-audit',
                    demo: 'https://audit.gaurav.dev',
                    technologies: ['Solidity', 'Web3.js', 'React', 'Node.js', 'MongoDB']
                }
            ],
            skills: {
                iot: ['Arduino & Raspberry Pi', 'Sensor Integration', 'MQTT Protocol', 'Cloud IoT Platforms'],
                robotics: ['ROS (Robot Operating System)', 'Computer Vision', 'Motion Control', 'Autonomous Navigation'],
                cybersecurity: ['Network Security', 'Penetration Testing', 'Cryptography', 'Vulnerability Assessment'],
                programming: ['Python & C++', 'JavaScript & Node.js', 'Java & Go', 'Database Management'],
                cloud: ['AWS & Azure', 'Docker & Kubernetes', 'CI/CD Pipelines', 'Infrastructure as Code'],
                tools: ['Git & Version Control', 'Linux Administration', 'API Development', 'Testing Frameworks']
            },
            settings: {
                colorScheme: 'earth',
                darkMode: true,
                animations: true,
                siteTitle: 'Gaurav - IoT, Robotics & Cybersecurity',
                metaDescription: 'Portfolio of Gaurav - Specialist in IoT, Robotics, and Cybersecurity solutions.',
                metaKeywords: 'IoT, Robotics, Cybersecurity, Portfolio, Tech',
                contactForm: true,
                contactEmail: 'contact@gaurav.dev',
                emailNotifications: true
            }
        };
        
        const savedData = localStorage.getItem('portfolio_data');
        return savedData ? JSON.parse(savedData) : defaultData;
    }
    
    savePortfolioData() {
        localStorage.setItem('portfolio_data', JSON.stringify(this.portfolioData));
        this.showNotification('Data saved successfully!', 'success');
        this.updateDashboardStats();
    }
    
    // Event Binding
    bindEvents() {
        // Login form
        document.getElementById('login-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            await this.login(username, password);
        });
        
        // Logout
        document.querySelector('.logout-btn').addEventListener('click', () => {
            this.logout();
        });
        
        // Navigation
        document.querySelectorAll('.nav-item:not(.logout-btn)').forEach(item => {
            item.addEventListener('click', () => {
                const section = item.dataset.section;
                this.showSection(section);
            });
        });
        
        // Profile form
        document.getElementById('profile-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveProfile();
        });
        
        // Project management
        document.getElementById('add-project-btn').addEventListener('click', () => {
            this.showProjectModal();
        });
        
        document.getElementById('project-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveProject();
        });
        
        // Skills management
        document.getElementById('save-skills-btn').addEventListener('click', () => {
            this.saveSkills();
        });
        
        // Settings
        document.getElementById('save-settings-btn').addEventListener('click', () => {
            this.saveSettings();
        });
        
        document.getElementById('reset-settings-btn').addEventListener('click', () => {
            this.resetSettings();
        });
        
        // Modal controls
        document.querySelectorAll('.modal-close').forEach(btn => {
            btn.addEventListener('click', () => {
                this.closeModal();
            });
        });
        
        // Click outside modal to close
        document.getElementById('project-modal').addEventListener('click', (e) => {
            if (e.target === e.currentTarget) {
                this.closeModal();
            }
        });
        
        // Preview site
        document.getElementById('preview-btn').addEventListener('click', () => {
            window.open('index.html', '_blank');
        });
        
        // Save all
        document.getElementById('save-all-btn').addEventListener('click', () => {
            this.savePortfolioData();
        });
        
        // Skills management
        this.bindSkillsEvents();
    }
    
    bindSkillsEvents() {
        // Add skill buttons
        document.querySelectorAll('.add-skill-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const category = e.target.dataset.category;
                this.addSkillField(category);
            });
        });
        
        // Remove skill buttons (event delegation)
        document.addEventListener('click', (e) => {
            if (e.target.closest('.remove-skill')) {
                e.target.closest('.skill-item').remove();
            }
        });
    }
    
    // Section Management
    showSection(sectionName) {
        // Update navigation
        document.querySelectorAll('.nav-item').forEach(item => {
            item.classList.remove('active');
        });
        document.querySelector(`[data-section="${sectionName}"]`).classList.add('active');
        
        // Update content
        document.querySelectorAll('.admin-section').forEach(section => {
            section.classList.remove('active');
        });
        document.getElementById(`${sectionName}-section`).classList.add('active');
        
        // Update header
        const titles = {
            dashboard: 'Dashboard',
            profile: 'Profile Management',
            projects: 'Project Management',
            skills: 'Skills Management',
            settings: 'Site Settings'
        };
        
        document.getElementById('section-title').textContent = titles[sectionName];
        document.getElementById('current-section').textContent = titles[sectionName];
    }
    
    // Profile Management
    loadProfile() {
        const profile = this.portfolioData.profile;
        
        document.getElementById('full-name').value = profile.fullName;
        document.getElementById('title').value = profile.title;
        document.getElementById('bio').value = profile.bio;
        document.getElementById('email').value = profile.email;
        document.getElementById('phone').value = profile.phone;
        document.getElementById('location').value = profile.location;
        document.getElementById('linkedin').value = profile.linkedin;
        document.getElementById('github').value = profile.github;
        document.getElementById('resume').value = profile.resume;
    }
    
    saveProfile() {
        const formData = new FormData(document.getElementById('profile-form'));
        
        this.portfolioData.profile = {
            fullName: formData.get('fullName'),
            title: formData.get('title'),
            bio: formData.get('bio'),
            email: formData.get('email'),
            phone: formData.get('phone'),
            location: formData.get('location'),
            linkedin: formData.get('linkedin'),
            github: formData.get('github'),
            resume: formData.get('resume')
        };
        
        this.savePortfolioData();
        this.showNotification('Profile updated successfully!', 'success');
    }
    
    // Project Management
    loadProjects() {
        const container = document.getElementById('admin-projects-grid');
        if (container) {
            container.innerHTML = '';
            
            this.portfolioData.projects.forEach(project => {
                const projectCard = this.createProjectCard(project);
                container.appendChild(projectCard);
            });
        }
    }
    
    createProjectCard(project) {
        const card = document.createElement('div');
        card.className = 'admin-project-card';
        card.innerHTML = `
            <div class="project-card-header">
                <h3>${project.name}</h3>
                <div class="project-actions">
                    <button class="project-action-btn edit" onclick="adminPanel.editProject(${project.id})">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="project-action-btn delete" onclick="adminPanel.deleteProject(${project.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
            <div class="project-category-badge">${project.category}</div>
            <p class="project-description">${project.description}</p>
            <div class="project-tech-tags">
                ${project.technologies.map(tech => `<span class="tech-tag-small">${tech}</span>`).join('')}
            </div>
            <div class="project-links">
                ${project.github ? `<a href="${project.github}" target="_blank" class="project-link-btn"><i class="fab fa-github"></i></a>` : ''}
                ${project.demo ? `<a href="${project.demo}" target="_blank" class="project-link-btn"><i class="fas fa-external-link-alt"></i></a>` : ''}
            </div>
        `;
        
        return card;
    }
    
    showProjectModal(project = null) {
        const modal = document.getElementById('project-modal');
        const form = document.getElementById('project-form');
        const title = document.getElementById('modal-title');
        
        if (project) {
            title.textContent = 'Edit Project';
            document.getElementById('project-name').value = project.name;
            document.getElementById('project-category').value = project.category;
            document.getElementById('project-description').value = project.description;
            document.getElementById('project-github').value = project.github || '';
            document.getElementById('project-demo').value = project.demo || '';
            document.getElementById('project-technologies').value = project.technologies.join(', ');
            this.currentEditingProject = project;
        } else {
            title.textContent = 'Add New Project';
            form.reset();
            this.currentEditingProject = null;
        }
        
        modal.classList.add('active');
    }
    
    closeModal() {
        const modal = document.getElementById('project-modal');
        if (modal) {
            modal.classList.remove('active');
        }
        this.currentEditingProject = null;
    }
    
    saveProject() {
        const formData = new FormData(document.getElementById('project-form'));
        
        const projectData = {
            name: formData.get('name'),
            category: formData.get('category'),
            description: formData.get('description'),
            github: formData.get('github'),
            demo: formData.get('demo'),
            technologies: formData.get('technologies').split(',').map(tech => tech.trim())
        };
        
        if (this.currentEditingProject) {
            // Edit existing project
            const index = this.portfolioData.projects.findIndex(p => p.id === this.currentEditingProject.id);
            this.portfolioData.projects[index] = { ...this.currentEditingProject, ...projectData };
            this.showNotification('Project updated successfully!', 'success');
        } else {
            // Add new project
            const newProject = {
                id: Date.now(),
                ...projectData
            };
            this.portfolioData.projects.push(newProject);
            this.showNotification('Project added successfully!', 'success');
        }
        
        this.savePortfolioData();
        this.loadProjects();
        this.closeModal();
    }
    
    editProject(id) {
        const project = this.portfolioData.projects.find(p => p.id === id);
        if (project) {
            this.showProjectModal(project);
        }
    }
    
    deleteProject(id) {
        if (confirm('Are you sure you want to delete this project?')) {
            this.portfolioData.projects = this.portfolioData.projects.filter(p => p.id !== id);
            this.savePortfolioData();
            this.loadProjects();
            this.showNotification('Project deleted successfully!', 'success');
        }
    }
    
    // Utility methods
    showNotification(message, type = 'info') {
        const container = document.getElementById('notification-container');
        if (container) {
            const notification = document.createElement('div');
            notification.className = `notification ${type}`;
            notification.textContent = message;
            
            container.appendChild(notification);
            
            // Auto remove after 5 seconds
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 5000);
        }
    }
    
    // Dashboard stats
    updateDashboardStats() {
        const projectsCount = document.getElementById('projects-count');
        if (projectsCount) {
            projectsCount.textContent = this.portfolioData.projects.length;
        }
        
        const skillsCount = document.getElementById('skills-count');
        if (skillsCount) {
            const totalSkills = Object.values(this.portfolioData.skills)
                .reduce((total, categorySkills) => total + categorySkills.length, 0);
            skillsCount.textContent = totalSkills;
        }
        
        const visitorsCount = document.getElementById('visitors-count');
        if (visitorsCount) {
            const visitorCount = localStorage.getItem('visitor_count') || '1,234';
            visitorsCount.textContent = visitorCount;
        }
    }
}

// Initialize Admin Panel
const adminPanel = new AdminPanel();

// Make adminPanel globally accessible for onclick events
window.adminPanel = adminPanel;

// Initialize after DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Load profile data when available
    setTimeout(() => {
        if (typeof adminPanel.loadProfile === 'function') {
            try {
                adminPanel.loadProfile();
            } catch (e) {
                console.log('Profile load skipped - elements not found');
            }
        }
    }, 500);
});
