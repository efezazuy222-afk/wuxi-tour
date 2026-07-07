// @ts-nocheck
import { defineConfig } from "astro/config";
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import icon from "astro-icon";
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  site: 'https://wuxidaoyou.com',
  base: '/',
  output: 'static',

  integrations: [
    sitemap({
      i18n: {
        defaultLocale: 'zh',
        locales: {
          zh: 'zh-CN',
        },
      },
      changefreq: 'weekly',
      priority: 0.7,
      lastmod: new Date(),
      serialize(item) {
        if (item.url === 'https://wuxidaoyou.com/') {
          item.priority = 1.0;
        }
        if (item.url.includes('/tours/')) {
          item.changefreq = 'daily';
          item.priority = 0.8;
        }
        if (item.url.includes('/blogs/')) {
          item.changefreq = 'weekly';
          item.priority = 0.6;
        }
        return item;
      },
    }),
    icon({
       include: {
        bi: ['gear-fill','list', 'x-lg', 'arrow-up','star-fill','person-badge','shield-check','people','leaf', 'sliders','headset','globe2','award','house','compass','dash-lg','plus-lg',
          'star-half','arrow-right', 'facebook','twitter-x','link-45deg', 'tiktok','linkedin','instagram','chevron-left','chevron-right','chevron-down','chevron-up', 'calendar-event', 'clock','check-circle','geo-alt',
          'send','whatsapp','envelope','telephone',
        ],
      }
    }),
    mdx(),
  ],

  vite: {
    plugins: [tailwindcss()]
  },
});
