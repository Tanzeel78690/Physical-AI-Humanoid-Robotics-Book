import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

const config: Config = {
  title: 'My Site',
  tagline: 'Dinosaurs are cool',
  favicon: 'img/favicon.ico',

  // Future flags, see https://docusaurus.io/docs/api/docusaurus-config#future
  future: {
    v4: true, // Improve compatibility with the upcoming Docusaurus v4
  },

  // Set the production url of your site here
  url: 'https://your-docusaurus-site.example.com',
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<projectName>/'
  baseUrl: '/',

  // GitHub pages deployment config.
  // If you aren't using GitHub pages, you don't need these.
  organizationName: 'facebook', // Usually your GitHub org/user name.
  projectName: 'docusaurus', // Usually your repo name.

  onBrokenLinks: 'throw',

  // Even if you don't use internationalization, you can use this field to set
  // useful metadata like html lang. For example, if your site is Chinese, you
  // may want to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: './sidebars.ts',
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl:
            'https://github.com/facebook/docusaurus/tree/main/packages/create-docusaurus/templates/shared/',
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    // Replace with your project's social card
    image: 'img/docusaurus-social-card.jpg',
    colorMode: {
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: 'Physical AI & Humanoid Robotics',
      logo: {
        alt: 'My Site Logo',
        src: 'img/Logo (2).png',
      },
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'tutorialSidebar',
          position: 'left',
          label: 'Book',
        },
      ],
    },
    footer: {
  style: 'dark',
  links: [
        {
          title: 'Intro And Modules',
          items: [
            {
              label: 'Introduction',
              to: '/docs/intro',
            },
            {
              label: 'Module 1',
              to: '/docs/module1-ros2-nervous-system/intro_ros2',
            },
            {
              label: 'Module 2',
              to: '/docs/module2-digital-twin/gazebo_physics',
            },
            {
              label: 'Module 3',
              to: '/docs/module3-ai-robot-brain/intro',
            },
            {
              label: 'Module 4',
              to: '/docs/module4-vla-llm-robotics/integrating_llm_ros2',
            }
          ],
        },
    {
  title: 'Community',
  items: [
    {
      label: '🔗 LinkedIn',
      href: 'https://www.linkedin.com/in/YOUR_USERNAME',
    },
    {
      label: '🐦 Twitter / X',
      href: 'https://twitter.com/YOUR_USERNAME',
    },
    {
      label: '📘 Facebook',
      href: 'https://facebook.com/YOUR_USERNAME',
    },
    {
      label: '🐙 GitHub',
      href: 'https://github.com/YOUR_USERNAME',
    },
  ],
},
{
  title: 'Contact',
  items: [
    {
      label: '📧 unzilaf396@gmail.com',
      href: 'mailto:unzilaf396@gmail.com',
    },
    {
      label: '📞 +92-3148790089',
      href: 'tel:+923148790089',
    },
    {
      label: '📍 Karachi, Pakistan',
      href: 'https://www.google.com/maps/place/Karachi,+Pakistan',
    },
      ],
    },
  ],
  copyright: `© ${new Date().getFullYear()} Physical AI & Humanoid Robotics. Built with passion.`,
},

    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
