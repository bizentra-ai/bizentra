import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
const allowedHosts = [
  'bizentra.site',
  'www.bizentra.site',
  'bizentraai-fe263694.appliedintelligencecorporation.com',
  'bizentraai-fe263694.aic.com'
];
export default defineConfig({
  plugins:[react()],
  server:{port:5173,strictPort:true,allowedHosts,proxy:{'/api':'http://127.0.0.1:8000'}},
  preview:{host:'0.0.0.0',port:5173,strictPort:true,allowedHosts}
});
