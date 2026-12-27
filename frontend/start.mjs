import { preview } from 'vite';

const port = Number(process.env.PORT || 5173);
const allowedHosts = [
  'bizentra.site',
  'www.bizentra.site',
  'bizentraai-fe263694.appliedintelligencecorporation.com',
  'bizentraai-fe263694.aic.com'
];
const server = await preview({
  preview: {
    host: '0.0.0.0',
    port,
    strictPort: true,
    allowedHosts,
  },
});

server.printUrls();
