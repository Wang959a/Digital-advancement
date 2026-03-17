// 松江数字政务每日简报 - 动态数据加载与渲染

let globalData = null;

// 初始化
document.addEventListener('DOMContentLoaded', function() {
    // 初始化日期显示
    initDateDisplay();

    // 加载数据
    loadData();

    // 初始化Tab切换
    initBureauTabs();
    initSongjiangTabs();

    // 初始化锚点导航高亮
    initAnchorNavigation();

    // 初始化平滑滚动
    initSmoothScroll();
});

// 加载数据
async function loadData() {
    try {
        const response = await fetch('data.json');
        globalData = await response.json();

        // 渲染各板块内容
        renderBureauDynamics();
        renderDigitalGlobal();
        renderSongjiang();

        // 更新时间显示
        document.getElementById('updateTime').textContent = `更新时间：${globalData.update_time}`;

    } catch (error) {
        console.error('加载数据失败:', error);
        document.getElementById('updateTime').textContent = '更新时间：加载失败';
    }
}

// 渲染司局动态
function renderBureauDynamics() {
    const container = document.getElementById('bureauNews');
    const allNews = [
        ...(globalData.bureau_dynamics.national || []),
        ...(globalData.bureau_dynamics.shanghai || []),
        ...(globalData.bureau_dynamics.districts || [])
    ];

    container.innerHTML = allNews.map(news => {
        const tagClass = getCategoryTagClass(news.category);
        const highlight = news.highlight ? `<span class="highlight">${news.highlight}</span>` : '';

        return `
            <article class="news-card" data-category="${news.category}">
                <div class="card-header">
                    <span class="tag ${tagClass}">${news.source}</span>
                    <span class="date">${news.date}</span>
                </div>
                <h3 class="card-title">${news.title}</h3>
                <div class="card-footer">
                    <a href="${news.url}" target="_blank" class="read-more">阅读全文 →</a>
                    ${highlight}
                </div>
            </article>
        `;
    }).join('');
}

// 渲染数字出海
function renderDigitalGlobal() {
    // 渲染全国动态
    const timelineContainer = document.getElementById('digitalGlobalNews');
    const newsList = globalData.digital_global.news || [];

    timelineContainer.innerHTML = newsList.map((news, index) => {
        const tags = (news.tags || []).map(tag => `<span class="tag tag-${getTagClass(tag)}">${tag}</span>`).join('');

        return `
            <article class="timeline-item">
                <div class="timeline-marker"></div>
                <div class="timeline-content">
                    <span class="date">${news.date}</span>
                    <h4><a href="${news.url}" target="_blank">${news.title}</a></h4>
                    <p>${news.source || ''}</p>
                    <div class="tags">${tags}</div>
                </div>
            </article>
        `;
    }).join('');

    // 渲染松江思路推荐
    const strategyContainer = document.getElementById('strategyCard');
    const strategy = globalData.digital_global.strategy || {};

    const industryPoints = (strategy.产业结合点 || []).map(point =>
        `<li><strong>${point.name}</strong>：${point.description}</li>`
    ).join('');

    const strategyItems = (strategy.推荐策略 || []).map((item, index) => `
        <div class="strategy-item">
            <span class="strategy-number">${index + 1}</span>
            <div class="strategy-text">
                <strong>${item.title}</strong>
                <p>${item.content}</p>
            </div>
        </div>
    `).join('');

    strategyContainer.innerHTML = `
        <div class="strategy-header">
            <span class="strategy-icon">💡</span>
            <h3>松江思路推荐</h3>
        </div>
        <div class="strategy-content">
            <div class="strategy-section">
                <h4>📌 关联动态</h4>
                <p class="reference-news">${strategy.关联动态 || ''}</p>
            </div>
            <div class="strategy-section">
                <h4>🔗 产业结合点</h4>
                <ul class="industry-points">${industryPoints}</ul>
            </div>
            <div class="strategy-section">
                <h4>📋 推荐策略</h4>
                ${strategyItems}
            </div>
        </div>
    `;
}

// 渲染松江要闻
function renderSongjiang() {
    // 渲染重大项目
    const projectsGrid = document.getElementById('projectsGrid');
    const projects = globalData.songjiang.projects || [];

    projectsGrid.innerHTML = projects.map(project => {
        const statusClass = getStatusClass(project.status);

        return `
            <article class="project-card">
                <div class="project-header">
                    <h3>${project.name}</h3>
                    <span class="project-status ${statusClass}">${project.status}</span>
                </div>
                <div class="project-info">
                    <div class="info-item">
                        <span class="label">总投资</span>
                        <span class="value">${project.investment || '-'}</span>
                    </div>
                    <div class="info-item">
                        <span class="label">${project.area ? '建筑面积' : '接入企业'}</span>
                        <span class="value">${project.area || project.enterprises || '-'}</span>
                    </div>
                    <div class="info-item">
                        <span class="label">预计完工</span>
                        <span class="value">${project.completion || '-'}</span>
                    </div>
                </div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${project.progress}%"></div>
                </div>
                <p class="project-desc">${project.description}</p>
            </article>
        `;
    }).join('');

    // 渲染委办动态
    const departmentsList = document.getElementById('departmentsList');
    const departments = globalData.songjiang.departments || [];

    departmentsList.innerHTML = departments.map(dept => `
        <article class="department-item">
            <div class="dept-header">
                <span class="dept-name">${dept.dept}</span>
                <span class="doc-date">${dept.date}</span>
            </div>
            <h4>${dept.title}</h4>
        </article>
    `).join('');

    // 渲染街镇联播
    const townsGrid = document.getElementById('townsGrid');
    const towns = globalData.songjiang.towns || [];

    townsGrid.innerHTML = towns.map(town => `
        <article class="town-card">
            <div class="town-header">
                <span class="town-name">${town.name}</span>
            </div>
            <h4>${town.title}</h4>
            <p>${town.content}</p>
            <span class="town-tag">${town.tag}</span>
        </article>
    `).join('');
}

// 辅助函数
function getCategoryTagClass(category) {
    const classes = {
        'national': 'tag-national',
        'shanghai': 'tag-shanghai',
        'districts': 'tag-district'
    };
    return classes[category] || 'tag-national';
}

function getTagClass(tag) {
    const tagMap = {
        '政策解读': 'policy',
        '数据速递': 'data',
        '试点动态': 'pilot',
        '国际合作': 'international',
        '数字贸易': 'trade',
        '跨境电商': 'ecommerce',
        '长三角': 'yangtze',
        'RCEP': 'rcep',
        '数字服务': 'service'
    };
    return tagMap[tag] || 'policy';
}

function getStatusClass(status) {
    const statusMap = {
        '在建': 'status-progress',
        '新开工': 'status-started',
        '已竣工': 'status-completed'
    };
    return statusMap[status] || 'status-progress';
}

// 初始化日期显示
function initDateDisplay() {
    const dateElement = document.getElementById('currentDate');
    const weekdayElement = document.getElementById('currentWeekday');

    const now = new Date();
    const year = now.getFullYear();
    const month = String(now.getMonth() + 1).padStart(2, '0');
    const day = String(now.getDate()).padStart(2, '0');
    dateElement.textContent = `${year}年${month}月${day}日`;

    const weekdays = ['星期日', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六'];
    weekdayElement.textContent = weekdays[now.getDay()];
}

// 初始化司局动态Tab切换
function initBureauTabs() {
    const tabButtons = document.querySelectorAll('.tab-btn');
    const newsCards = document.querySelectorAll('.news-card');

    tabButtons.forEach(button => {
        button.addEventListener('click', function() {
            tabButtons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');

            const tabCategory = this.dataset.tab;

            newsCards.forEach(card => {
                const cardCategory = card.dataset.category;
                if (tabCategory === 'all' || tabCategory === cardCategory) {
                    card.classList.remove('hidden');
                } else {
                    card.classList.add('hidden');
                }
            });
        });
    });
}

// 初始化松江板块Tab切换
function initSongjiangTabs() {
    const tabButtons = document.querySelectorAll('.songjiang-tab');
    const panels = document.querySelectorAll('.songjiang-panel');

    tabButtons.forEach(button => {
        button.addEventListener('click', function() {
            tabButtons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');

            const targetPanel = this.dataset.panel;

            panels.forEach(panel => {
                if (panel.id === targetPanel) {
                    panel.classList.add('active');
                } else {
                    panel.classList.remove('active');
                }
            });
        });
    });
}

// 初始化锚点导航高亮
function initAnchorNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    const sections = document.querySelectorAll('.section');

    window.addEventListener('scroll', function() {
        let current = '';

        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;

            if (scrollY >= sectionTop - 200) {
                current = section.getAttribute('id');
            }
        });

        navItems.forEach(item => {
            item.classList.remove('active');
            if (item.getAttribute('href') === `#${current}`) {
                item.classList.add('active');
            }
        });
    });
}

// 初始化平滑滚动
function initSmoothScroll() {
    const navItems = document.querySelectorAll('.nav-item');

    navItems.forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();

            const targetId = this.getAttribute('href');
            const targetSection = document.querySelector(targetId);

            if (targetSection) {
                const targetPosition = targetSection.offsetTop - 80;

                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
}
