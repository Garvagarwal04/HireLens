import axios from "axios";
const api=axios.create({baseURL:"http://127.0.0.1:8000"});
api.interceptors.request.use(c=>{const t=localStorage.getItem("hirelens_token");if(t)c.headers.Authorization=`Bearer ${t}`;return c;});
export const authApi={register:d=>api.post("/api/auth/register",d),login:d=>api.post("/api/auth/login",d)};
export const resumeApi={upload:f=>{const d=new FormData();d.append("file",f);return api.post("/api/resumes/upload",d,{headers:{"Content-Type":"multipart/form-data"}})}};
export const analysisApi={analyze:d=>api.post("/api/analysis",d),history:()=>api.get("/api/analysis/history")};
export default api;
