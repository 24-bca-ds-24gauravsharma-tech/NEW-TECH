/**
 * API Client for SEC-PRO Backend
 * Handles all API communications for the admin panel
 */

class APIClient {
    constructor(baseURL = 'http://localhost:5000') {
        this.baseURL = baseURL;
        this.token = localStorage.getItem('admin_token');
    }

    // Helper method to make requests
    async makeRequest(endpoint, options = {}) {
        const url = `${this.baseURL}${endpoint}`;
        const defaultOptions = {
            headers: {
                'Content-Type': 'application/json',
            }
        };

        // Add authorization header if token exists
        if (this.token) {
            defaultOptions.headers['Authorization'] = `Bearer ${this.token}`;
        }

        // Merge options
        const requestOptions = {
            ...defaultOptions,
            ...options,
            headers: {
                ...defaultOptions.headers,
                ...options.headers
            }
        };

        try {
            const response = await fetch(url, requestOptions);
            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || `HTTP error! status: ${response.status}`);
            }

            return data;
        } catch (error) {
            console.error('API Request failed:', error);
            throw error;
        }
    }

    // Authentication methods
    async adminLogin(username, password) {
        try {
            const response = await this.makeRequest('/api/auth/admin/login', {
                method: 'POST',
                body: JSON.stringify({ username, password })
            });

            if (response.token) {
                this.token = response.token;
                localStorage.setItem('admin_token', response.token);
                localStorage.setItem('admin_user', JSON.stringify(response.admin));
            }

            return response;
        } catch (error) {
            throw error;
        }
    }

    async verifyToken() {
        try {
            const response = await this.makeRequest('/api/auth/verify-token', {
                method: 'POST'
            });
            return response;
        } catch (error) {
            this.logout();
            throw error;
        }
    }

    logout() {
        this.token = null;
        localStorage.removeItem('admin_token');
        localStorage.removeItem('admin_user');
    }

    // Dashboard methods
    async getDashboardData() {
        return await this.makeRequest('/api/admin/dashboard');
    }

    // Project methods
    async getProjects(page = 1, limit = 10, filters = {}) {
        const params = new URLSearchParams({
            page: page.toString(),
            limit: limit.toString(),
            ...filters
        });

        return await this.makeRequest(`/api/projects?${params}`);
    }

    async getFeaturedProjects(limit = 5) {
        return await this.makeRequest(`/api/projects/featured?limit=${limit}`);
    }

    async getProject(projectId) {
        return await this.makeRequest(`/api/projects/${projectId}`);
    }

    async createProject(projectData) {
        return await this.makeRequest('/api/projects', {
            method: 'POST',
            body: JSON.stringify(projectData)
        });
    }

    async updateProject(projectId, projectData) {
        return await this.makeRequest(`/api/projects/${projectId}`, {
            method: 'PUT',
            body: JSON.stringify(projectData)
        });
    }

    async deleteProject(projectId) {
        return await this.makeRequest(`/api/projects/${projectId}`, {
            method: 'DELETE'
        });
    }

    async likeProject(projectId) {
        return await this.makeRequest(`/api/projects/${projectId}/like`, {
            method: 'POST'
        });
    }

    async searchProjects(query, page = 1, limit = 10) {
        const params = new URLSearchParams({
            q: query,
            page: page.toString(),
            limit: limit.toString()
        });

        return await this.makeRequest(`/api/projects/search?${params}`);
    }

    // Admin project management
    async getAdminProjects(page = 1, limit = 20) {
        return await this.makeRequest(`/api/admin/projects?page=${page}&limit=${limit}`);
    }

    // Utility methods
    isLoggedIn() {
        return !!this.token;
    }

    getStoredAdmin() {
        const adminData = localStorage.getItem('admin_user');
        return adminData ? JSON.parse(adminData) : null;
    }

    // Health check
    async checkHealth() {
        return await this.makeRequest('/api/health');
    }
}

// Create global API client instance
window.apiClient = new APIClient();

// Helper functions for admin panel
window.AdminAPI = {
    // Initialize admin panel
    async init() {
        try {
            // Check if user is logged in
            if (apiClient.isLoggedIn()) {
                try {
                    await apiClient.verifyToken();
                    this.showDashboard();
                } catch (error) {
                    this.showLogin();
                }
            } else {
                this.showLogin();
            }
        } catch (error) {
            console.error('Failed to initialize admin panel:', error);
            this.showLogin();
        }
    },

    // Show login screen
    showLogin() {
        document.getElementById('login-screen').style.display = 'flex';
        document.getElementById('admin-dashboard').style.display = 'none';
    },

    // Show dashboard
    showDashboard() {
        document.getElementById('login-screen').style.display = 'none';
        document.getElementById('admin-dashboard').style.display = 'flex';
        this.loadDashboardData();
    },

    // Handle login
    async handleLogin(event) {
        event.preventDefault();
        
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;

        if (!username || !password) {
            this.showNotification('Please enter both username and password', 'error');
            return;
        }

        try {
            const response = await apiClient.adminLogin(username, password);
            this.showNotification('Login successful!', 'success');
            this.showDashboard();
        } catch (error) {
            this.showNotification(error.message || 'Login failed', 'error');
        }
    },

    // Load dashboard data
    async loadDashboardData() {
        try {
            const data = await apiClient.getDashboardData();
            this.updateDashboard(data.dashboard);
        } catch (error) {
            console.error('Failed to load dashboard data:', error);
            this.showNotification('Failed to load dashboard data', 'error');
        }
    },

    // Update dashboard with data
    updateDashboard(dashboardData) {
        // Update project count
        const projectsCount = document.getElementById('projects-count');
        if (projectsCount) {
            projectsCount.textContent = dashboardData.statistics.projects.total;
        }

        // Update other statistics as needed
        console.log('Dashboard data loaded:', dashboardData);
    },

    // Load projects for admin
    async loadAdminProjects(page = 1) {
        try {
            const data = await apiClient.getAdminProjects(page);
            this.displayProjects(data.projects, data.pagination);
        } catch (error) {
            console.error('Failed to load projects:', error);
            this.showNotification('Failed to load projects', 'error');
        }
    },

    // Display projects in admin panel
    displayProjects(projects, pagination) {
        const container = document.getElementById('admin-projects-grid');
        if (!container) return;

        container.innerHTML = '';

        projects.forEach(project => {
            const projectCard = document.createElement('div');
            projectCard.className = 'admin-project-card';
            projectCard.innerHTML = `
                <div class="project-header">
                    <h4>${project.title}</h4>
                    <div class="project-actions">
                        <button onclick="AdminAPI.editProject('${project._id}')" class="btn-edit">
                            <i class="fas fa-edit"></i>
                        </button>
                        <button onclick="AdminAPI.deleteProject('${project._id}')" class="btn-delete">
                            <i class="fas fa-trash"></i>
                        </button>
                    </div>
                </div>
                <p class="project-description">${project.description}</p>
                <div class="project-meta">
                    <span class="project-category">${project.category}</span>
                    <span class="project-stats">
                        <i class="fas fa-eye"></i> ${project.views || 0}
                        <i class="fas fa-heart"></i> ${project.likes || 0}
                    </span>
                </div>
                <div class="project-status">
                    <span class="status ${project.is_published ? 'published' : 'draft'}">
                        ${project.is_published ? 'Published' : 'Draft'}
                    </span>
                    ${project.is_featured ? '<span class="featured">Featured</span>' : ''}
                </div>
            `;
            container.appendChild(projectCard);
        });
    },

    // Edit project
    async editProject(projectId) {
        console.log('Edit project:', projectId);
        // Implementation for editing project
        this.showNotification('Edit functionality coming soon', 'info');
    },

    // Delete project
    async deleteProject(projectId) {
        if (confirm('Are you sure you want to delete this project?')) {
            try {
                await apiClient.deleteProject(projectId);
                this.showNotification('Project deleted successfully', 'success');
                this.loadAdminProjects();
            } catch (error) {
                this.showNotification('Failed to delete project', 'error');
            }
        }
    },

    // Show notification
    showNotification(message, type = 'info') {
        const container = document.getElementById('notification-container') || document.body;
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.textContent = message;

        container.appendChild(notification);

        // Auto remove after 3 seconds
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 3000);
    },

    // Handle logout
    logout() {
        apiClient.logout();
        this.showLogin();
        this.showNotification('Logged out successfully', 'success');
    }
};

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    AdminAPI.init();
});