// Auto-detect: dev uses port 8080 (frontend) → points to 8000 (backend)
// Production: same origin serves both
const API_BASE = window.location.port === '8080'
    ? 'http://127.0.0.1:8000/api'
    : `${window.location.origin}/api`;
const Api = {
  token: localStorage.getItem('lp_token') || null,
  headers() {
    const h = {'Content-Type':'application/json'};
    if (this.token) h['Authorization'] = `Token ${this.token}`;
    return h;
  },
  async request(method, path, data=null) {
    const opts = {method, headers: this.headers()};
    if (data) opts.body = JSON.stringify(data);
    try {
      const resp = await fetch(`${API_BASE}${path}`, opts);
      const json = await resp.json();
      if (!resp.ok) throw json;
      return json;
    } catch(err) { console.error(`API ${method} ${path}:`, err); throw err; }
  },
  get: (path) => Api.request('GET', path),
  post: (path, data) => Api.request('POST', path, data),
  patch: (path, data) => Api.request('PATCH', path, data),
  async register(email, username, password) {
    const r = await this.post('/auth/register/', {email, username, password});
    this.token = r.token;
    localStorage.setItem('lp_token', r.token);
    localStorage.setItem('lp_user', JSON.stringify(r.user));
    return r;
  },
  async login(email, password) {
    const r = await this.post('/auth/login/', {email, password});
    this.token = r.token;
    localStorage.setItem('lp_token', r.token);
    localStorage.setItem('lp_user', JSON.stringify(r.user));
    return r;
  },
  logout() {
    this.post('/auth/logout/').catch(()=>{});
    this.token = null;
    localStorage.removeItem('lp_token');
    localStorage.removeItem('lp_user');
    window.location.href = '../index.html';
  },
  getUser() { try { return JSON.parse(localStorage.getItem('lp_user')); } catch { return null; } },
  isLoggedIn() { return !!this.token; },
  getCategories: () => Api.get('/topics/categories/'),
  getTrendingTopics: () => Api.get('/topics/trending/'),
  searchTopics: (q, level='') => Api.get(`/topics/search/?q=${encodeURIComponent(q)}&level=${level}`),
  generateRoadmap: (topic, level='complete') => Api.post('/roadmaps/generate/', {topic, level}),
  getRoadmap: (slug, level='complete') => Api.get(`/roadmaps/${slug}/?level=${level}`),
  getStep: (id) => Api.get(`/roadmaps/step/${id}/`),
  getVideosForStep: (stepId, lang='en') => Api.get(`/videos/step/${stepId}/?language=${lang}`),
  searchVideos: (q, lang='en') => Api.get(`/videos/search/?q=${encodeURIComponent(q)}&language=${lang}`),
  getDashboard: () => Api.get('/progress/dashboard/'),
  enrollRoadmap: (roadmap_id, topic_name, topic_slug) => Api.post('/progress/enroll/', {roadmap_id, topic_name, topic_slug}),
  markStep: (step_id, step_order, step_title, roadmap_id, action) => Api.post('/progress/mark-step/', {step_id, step_order, step_title, roadmap_id, action}),
  getRoadmapProgress: (roadmap_id) => Api.get(`/progress/roadmap/${roadmap_id}/`),
  getQuiz: (stepId) => Api.get(`/quizzes/step/${stepId}/`),
  submitQuiz: (stepId, answers) => Api.post(`/quizzes/step/${stepId}/submit/`, {answers}),
  chat: (message, topic, step_title, step_desc, session_key) => Api.post('/ai/chat/', {message, topic, step_title, step_desc, session_key}),
  generateNotes: (topic, step_title, step_desc) => Api.post('/ai/notes/', {topic, step_title, step_desc}),
  explain: (topic, concept, level='simple') => Api.post('/ai/explain/', {topic, concept, level}),
  getDocUrl: (topic) => Api.get(`/ai/doc-url/?topic=${encodeURIComponent(topic)}`),
};
function formatDuration(s){if(!s || s<=0)return '';const m=Math.floor(s/60);const h=Math.floor(m/60);const rm=m%60;return h?`${h}h ${rm}m`:`${m}m`;}
function formatNumber(n){if(n>=1e6)return(n/1e6).toFixed(1)+'M';if(n>=1000)return(n/1000).toFixed(0)+'K';return n;}
function showToast(msg,type='success'){const el=document.createElement('div');el.className=`fixed bottom-6 left-1/2 -translate-x-1/2 z-50 px-5 py-3 rounded-xl font-medium text-sm shadow-xl transition-all ${type==='error'?'bg-red-500':'bg-green-500'} text-white`;el.textContent=msg;document.body.appendChild(el);setTimeout(()=>el.remove(),3000);}
function renderMarkdown(t){if(!t)return'';return t.replace(/```(\w*)\n([\s\S]*?)```/g,'<pre class="code-block"><code>$2</code></pre>').replace(/`([^`]+)`/g,'<code class="inline-code">$1</code>').replace(/\*\*(.*?)\*\*/g,'<strong>$1</strong>').replace(/^## (.*)/gm,'<h3 class="notes-h3">$1</h3>').replace(/^# (.*)/gm,'<h2 class="notes-h2">$1</h2>').replace(/^- (.*)/gm,'<li>$1</li>').replace(/\n\n/g,'<br><br>');}
