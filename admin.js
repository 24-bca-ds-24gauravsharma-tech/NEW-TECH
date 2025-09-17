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
    checkAuthStatus() {
        const authToken = localStorage.getItem('admin_auth_token');
        const authTime = localStorage.getItem('admin_auth_time');
        
        if (authToken && authTime) {
            // Check if session is still valid (24 hours)
            const currentTime = new Date().getTime();
            const loginTime = parseInt(authTime);
            const sessionDuration = 24 * 60 * 60 * 1000; // 24 hours
            
            if (currentTime - loginTime < sessionDuration) {
                this.currentUser = JSON.parse(atob(authToken));
                this.showDashboard();
                return;
            }
        }
        
        this.showLogin();
    }
    
    login(username, password) {
        // Simple authentication (replace with your actual auth logic)
        const validCredentials = [
            { username: 'admin', password: 'admin123' },
            { username: 'gaurav', password: 'portfolio2024' }
        ];
        
        const user = validCredentials.find(cred => 
            cred.username === username && cred.password === password
        );
        
        if (user) {
            this.currentUser = user;
            const authToken = btoa(JSON.stringify(user));
            const authTime = new Date().getTime().toString();
            
            localStorage.setItem('admin_auth_token', authToken);
            localStorage.setItem('admin_auth_time', authTime);
            
            this.showNotification('Login successful!', 'success');
            this.showDashboard();
            return true;
        } else {
            this.showNotification('Invalid credentials. Try admin/admin123', 'error');
            return false;
        }
    }
    
    logout() {
        localStorage.removeItem('admin_auth_token');
        localStorage.removeItem('admin_auth_time');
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
        document.getElementById('login-form').addEventListener('submit', (e) => {
            e.preventDefault();
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            this.login(username, password);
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
            }\n        });\n        \n        // Preview site\n        document.getElementById('preview-btn').addEventListener('click', () => {\n            window.open('index.html', '_blank');\n        });\n        \n        // Save all\n        document.getElementById('save-all-btn').addEventListener('click', () => {\n            this.savePortfolioData();\n        });\n        \n        // Skills management\n        this.bindSkillsEvents();\n    }\n    \n    bindSkillsEvents() {\n        // Add skill buttons\n        document.querySelectorAll('.add-skill-btn').forEach(btn => {\n            btn.addEventListener('click', (e) => {\n                const category = e.target.dataset.category;\n                this.addSkillField(category);\n            });\n        });\n        \n        // Remove skill buttons (event delegation)\n        document.addEventListener('click', (e) => {\n            if (e.target.closest('.remove-skill')) {\n                e.target.closest('.skill-item').remove();\n            }\n        });\n    }\n    \n    // Section Management\n    showSection(sectionName) {\n        // Update navigation\n        document.querySelectorAll('.nav-item').forEach(item => {\n            item.classList.remove('active');\n        });\n        document.querySelector(`[data-section=\"${sectionName}\"]`).classList.add('active');\n        \n        // Update content\n        document.querySelectorAll('.admin-section').forEach(section => {\n            section.classList.remove('active');\n        });\n        document.getElementById(`${sectionName}-section`).classList.add('active');\n        \n        // Update header\n        const titles = {\n            dashboard: 'Dashboard',\n            profile: 'Profile Management',\n            projects: 'Project Management',\n            skills: 'Skills Management',\n            settings: 'Site Settings'\n        };\n        \n        document.getElementById('section-title').textContent = titles[sectionName];\n        document.getElementById('current-section').textContent = titles[sectionName];\n    }\n    \n    // Profile Management\n    loadProfile() {\n        const profile = this.portfolioData.profile;\n        \n        document.getElementById('full-name').value = profile.fullName;\n        document.getElementById('title').value = profile.title;\n        document.getElementById('bio').value = profile.bio;\n        document.getElementById('email').value = profile.email;\n        document.getElementById('phone').value = profile.phone;\n        document.getElementById('location').value = profile.location;\n        document.getElementById('linkedin').value = profile.linkedin;\n        document.getElementById('github').value = profile.github;\n        document.getElementById('resume').value = profile.resume;\n    }\n    \n    saveProfile() {\n        const formData = new FormData(document.getElementById('profile-form'));\n        \n        this.portfolioData.profile = {\n            fullName: formData.get('fullName'),\n            title: formData.get('title'),\n            bio: formData.get('bio'),\n            email: formData.get('email'),\n            phone: formData.get('phone'),\n            location: formData.get('location'),\n            linkedin: formData.get('linkedin'),\n            github: formData.get('github'),\n            resume: formData.get('resume')\n        };\n        \n        this.savePortfolioData();\n        this.showNotification('Profile updated successfully!', 'success');\n    }\n    \n    // Project Management\n    loadProjects() {\n        const container = document.getElementById('admin-projects-grid');\n        container.innerHTML = '';\n        \n        this.portfolioData.projects.forEach(project => {\n            const projectCard = this.createProjectCard(project);\n            container.appendChild(projectCard);\n        });\n    }\n    \n    createProjectCard(project) {\n        const card = document.createElement('div');\n        card.className = 'admin-project-card';\n        card.innerHTML = `\n            <div class=\"project-card-header\">\n                <h3>${project.name}</h3>\n                <div class=\"project-actions\">\n                    <button class=\"project-action-btn edit\" onclick=\"adminPanel.editProject(${project.id})\">\n                        <i class=\"fas fa-edit\"></i>\n                    </button>\n                    <button class=\"project-action-btn delete\" onclick=\"adminPanel.deleteProject(${project.id})\">\n                        <i class=\"fas fa-trash\"></i>\n                    </button>\n                </div>\n            </div>\n            <div class=\"project-category-badge\">${project.category}</div>\n            <p class=\"project-description\">${project.description}</p>\n            <div class=\"project-tech-tags\">\n                ${project.technologies.map(tech => `<span class=\"tech-tag-small\">${tech}</span>`).join('')}\n            </div>\n            <div class=\"project-links\">\n                ${project.github ? `<a href=\"${project.github}\" target=\"_blank\" class=\"project-link-btn\"><i class=\"fab fa-github\"></i></a>` : ''}\n                ${project.demo ? `<a href=\"${project.demo}\" target=\"_blank\" class=\"project-link-btn\"><i class=\"fas fa-external-link-alt\"></i></a>` : ''}\n            </div>\n        `;\n        \n        return card;\n    }\n    \n    showProjectModal(project = null) {\n        const modal = document.getElementById('project-modal');\n        const form = document.getElementById('project-form');\n        const title = document.getElementById('modal-title');\n        \n        if (project) {\n            title.textContent = 'Edit Project';\n            document.getElementById('project-name').value = project.name;\n            document.getElementById('project-category').value = project.category;\n            document.getElementById('project-description').value = project.description;\n            document.getElementById('project-github').value = project.github || '';\n            document.getElementById('project-demo').value = project.demo || '';\n            document.getElementById('project-technologies').value = project.technologies.join(', ');\n            this.currentEditingProject = project;\n        } else {\n            title.textContent = 'Add New Project';\n            form.reset();\n            this.currentEditingProject = null;\n        }\n        \n        modal.classList.add('active');\n    }\n    \n    closeModal() {\n        document.getElementById('project-modal').classList.remove('active');\n        this.currentEditingProject = null;\n    }\n    \n    saveProject() {\n        const formData = new FormData(document.getElementById('project-form'));\n        \n        const projectData = {\n            name: formData.get('name'),\n            category: formData.get('category'),\n            description: formData.get('description'),\n            github: formData.get('github'),\n            demo: formData.get('demo'),\n            technologies: formData.get('technologies').split(',').map(tech => tech.trim())\n        };\n        \n        if (this.currentEditingProject) {\n            // Edit existing project\n            const index = this.portfolioData.projects.findIndex(p => p.id === this.currentEditingProject.id);\n            this.portfolioData.projects[index] = { ...this.currentEditingProject, ...projectData };\n            this.showNotification('Project updated successfully!', 'success');\n        } else {\n            // Add new project\n            const newProject = {\n                id: Date.now(),\n                ...projectData\n            };\n            this.portfolioData.projects.push(newProject);\n            this.showNotification('Project added successfully!', 'success');\n        }\n        \n        this.savePortfolioData();\n        this.loadProjects();\n        this.closeModal();\n    }\n    \n    editProject(id) {\n        const project = this.portfolioData.projects.find(p => p.id === id);\n        if (project) {\n            this.showProjectModal(project);\n        }\n    }\n    \n    deleteProject(id) {\n        if (confirm('Are you sure you want to delete this project?')) {\n            this.portfolioData.projects = this.portfolioData.projects.filter(p => p.id !== id);\n            this.savePortfolioData();\n            this.loadProjects();\n            this.showNotification('Project deleted successfully!', 'success');\n        }\n    }\n    \n    // Skills Management\n    loadSkills() {\n        const skills = this.portfolioData.skills;\n        \n        Object.keys(skills).forEach(category => {\n            const container = document.querySelector(`[data-category=\"${category}\"]`);\n            if (container) {\n                container.innerHTML = '';\n                skills[category].forEach(skill => {\n                    this.addSkillField(category, skill);\n                });\n            }\n        });\n    }\n    \n    addSkillField(category, value = '') {\n        const container = document.querySelector(`[data-category=\"${category}\"]`);\n        const skillItem = document.createElement('div');\n        skillItem.className = 'skill-item';\n        skillItem.innerHTML = `\n            <input type=\"text\" value=\"${value}\" placeholder=\"Enter skill\">\n            <button type=\"button\" class=\"remove-skill\"><i class=\"fas fa-times\"></i></button>\n        `;\n        \n        container.appendChild(skillItem);\n    }\n    \n    saveSkills() {\n        const categories = ['iot', 'robotics', 'cybersecurity'];\n        \n        categories.forEach(category => {\n            const container = document.querySelector(`[data-category=\"${category}\"]`);\n            const inputs = container.querySelectorAll('input');\n            const skills = Array.from(inputs)\n                .map(input => input.value.trim())\n                .filter(skill => skill !== '');\n            \n            this.portfolioData.skills[category] = skills;\n        });\n        \n        this.savePortfolioData();\n        this.showNotification('Skills updated successfully!', 'success');\n    }\n    \n    // Settings Management\n    loadSettings() {\n        const settings = this.portfolioData.settings;\n        \n        document.getElementById('color-scheme').value = settings.colorScheme;\n        document.getElementById('dark-mode').checked = settings.darkMode;\n        document.getElementById('animations').checked = settings.animations;\n        document.getElementById('site-title').value = settings.siteTitle;\n        document.getElementById('meta-description').value = settings.metaDescription;\n        document.getElementById('meta-keywords').value = settings.metaKeywords;\n        document.getElementById('contact-form').checked = settings.contactForm;\n        document.getElementById('contact-email').value = settings.contactEmail;\n        document.getElementById('email-notifications').checked = settings.emailNotifications;\n    }\n    \n    saveSettings() {\n        this.portfolioData.settings = {\n            colorScheme: document.getElementById('color-scheme').value,\n            darkMode: document.getElementById('dark-mode').checked,\n            animations: document.getElementById('animations').checked,\n            siteTitle: document.getElementById('site-title').value,\n            metaDescription: document.getElementById('meta-description').value,\n            metaKeywords: document.getElementById('meta-keywords').value,\n            contactForm: document.getElementById('contact-form').checked,\n            contactEmail: document.getElementById('contact-email').value,\n            emailNotifications: document.getElementById('email-notifications').checked\n        };\n        \n        this.savePortfolioData();\n        this.showNotification('Settings saved successfully!', 'success');\n    }\n    \n    resetSettings() {\n        if (confirm('Are you sure you want to reset all settings to default?')) {\n            const defaultSettings = {\n                colorScheme: 'earth',\n                darkMode: true,\n                animations: true,\n                siteTitle: 'Gaurav - IoT, Robotics & Cybersecurity',\n                metaDescription: 'Portfolio of Gaurav - Specialist in IoT, Robotics, and Cybersecurity solutions.',\n                metaKeywords: 'IoT, Robotics, Cybersecurity, Portfolio, Tech',\n                contactForm: true,\n                contactEmail: 'contact@gaurav.dev',\n                emailNotifications: true\n            };\n            \n            this.portfolioData.settings = defaultSettings;\n            this.loadSettings();\n            this.savePortfolioData();\n            this.showNotification('Settings reset to default!', 'success');\n        }\n    }\n    \n    // Dashboard\n    updateDashboardStats() {\n        document.getElementById('projects-count').textContent = this.portfolioData.projects.length;\n        \n        const totalSkills = Object.values(this.portfolioData.skills)\n            .reduce((total, categorySkills) => total + categorySkills.length, 0);\n        document.getElementById('skills-count').textContent = totalSkills;\n        \n        // Simulate visitor count (in real app, this would come from analytics)\n        const visitorCount = localStorage.getItem('visitor_count') || '1,234';\n        document.getElementById('visitors-count').textContent = visitorCount;\n    }\n    \n    // Utilities\n    showNotification(message, type = 'info') {\n        const container = document.getElementById('notification-container');\n        const notification = document.createElement('div');\n        notification.className = `notification ${type}`;\n        notification.textContent = message;\n        \n        container.appendChild(notification);\n        \n        // Auto remove after 5 seconds\n        setTimeout(() => {\n            if (notification.parentNode) {\n                notification.parentNode.removeChild(notification);\n            }\n        }, 5000);\n    }\n    \n    // Data Export/Import\n    exportData() {\n        const dataStr = JSON.stringify(this.portfolioData, null, 2);\n        const dataBlob = new Blob([dataStr], { type: 'application/json' });\n        const url = URL.createObjectURL(dataBlob);\n        \n        const link = document.createElement('a');\n        link.href = url;\n        link.download = 'portfolio-data.json';\n        link.click();\n        \n        URL.revokeObjectURL(url);\n        this.showNotification('Data exported successfully!', 'success');\n    }\n    \n    importData(file) {\n        const reader = new FileReader();\n        reader.onload = (e) => {\n            try {\n                const importedData = JSON.parse(e.target.result);\n                this.portfolioData = importedData;\n                this.savePortfolioData();\n                this.loadProjects();\n                this.loadSkills();\n                this.loadSettings();\n                this.updateDashboardStats();\n                this.showNotification('Data imported successfully!', 'success');\n            } catch (error) {\n                this.showNotification('Error importing data. Please check the file format.', 'error');\n            }\n        };\n        reader.readAsText(file);\n    }\n}\n\n// Initialize Admin Panel\nconst adminPanel = new AdminPanel();\n\n// Make adminPanel globally accessible for onclick events\nwindow.adminPanel = adminPanel;\n\n// Initialize enhanced buttons after DOM is loaded\ndocument.addEventListener('DOMContentLoaded', function() {\n    // Enhanced buttons initialization from main script\n    if (typeof initEnhancedButtons === 'function') {\n        initEnhancedButtons();\n    }\n    \n    // Load profile data when profile section is shown\n    setTimeout(() => {\n        adminPanel.loadProfile();\n        adminPanel.loadSettings();\n    }, 500);\n});\n\n// Auto-save functionality\nsetInterval(() => {\n    if (adminPanel.currentUser) {\n        const backup = JSON.parse(JSON.stringify(adminPanel.portfolioData));\n        localStorage.setItem('portfolio_backup', JSON.stringify(backup));\n    }\n}, 5 * 60 * 1000); // Auto-backup every 5 minutes"