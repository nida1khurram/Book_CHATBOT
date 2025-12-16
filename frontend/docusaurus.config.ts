import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';
import webpack from 'webpack'; // Import webpack

const config: Config = {
  title: 'Physical AI & Humanoid Robotics',
  tagline: 'Interactive Learning Platform',
  favicon: 'img/favicon.ico',

  // Corrected: Set the production url of your site here
  url: 'https://nida1khurram.github.io/',
  // Corrected: Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<project-name>/'
  baseUrl: '/',
  trailingSlash: true,

  // customFields: {
  //   backendUrl: process.env.BACKEND_URL || 'http://localhost:8000', // Moved to webpack DefinePlugin
  // },

  organizationName: 'nida1khurram',
  projectName: 'Book_CHATBOT',
  deploymentBranch: 'gh-pages',

  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'warn',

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
          editUrl:
            'https://github.com/nida1khurram/hack-Gemini/tree/main/',
        },
        blog: {
          showReadingTime: true,
          editUrl:
            'https://github.com/nida1khurram/hack-Gemini/tree/main/',
        },
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  plugins: [
    // [
    //   require.resolve('@easyops-cn/docusaurus-search-local'),
    //   {
    //     hashed: true,
    //   },
    // ],
    // Custom plugin to configure Webpack
    function customWebpackConfigPlugin() {
      return {
        name: 'custom-webpack-config-plugin',
        configureWebpack() {
          return {
            plugins: [
              new webpack.DefinePlugin({
                'process.env.DOCUSAURUS_CHATBOT_API_URL': JSON.stringify(process.env.DOCUSAURUS_CHATBOT_API_URL || 'http://localhost:8000'),
                'process.env.NODE_ENV': JSON.stringify(process.env.NODE_ENV || 'development'),
              }),
            ],
          };
        },
      };
    },
  ],

  themeConfig: {
    image: 'img/docusaurus-social-card.jpg',
    navbar: {
      title: 'Physical AI & Humanoid Robotics',
      logo: {
        alt: 'Site Logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'tutorialSidebar',
          position: 'left',
          label: 'Modules',
        },
        {to: '/blog', label: 'Blog', position: 'left'},
        {
          href: 'https://github.com/nida1khurram/hack-Gemini/tree/main',
          label: 'GitHub',
          position: 'right',
        },
        {
          label: 'Login',
          to: '/docs/intro',
          position: 'right',
          className: 'navbar-login-btn',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Docs',
          items: [
            {
              label: 'ROS 2',
              to: '/docs/module1',
            },
            {
              label: 'Humanoid Robotics',
              to: '/docs/module2',
            },
            {
              label: 'AI Integration',
              to: '/docs/module3',
            },
            {
              label: 'Advanced Topics',
              to: '/docs/module4',
            },
          ],
        },
        {
          title: 'Community',
          items: [
            {
              label: 'Stack Overflow',
              href: 'https://stackoverflow.com/questions/tagged/docusaurus',
            },
            {
              label: 'Discord',
              href: 'https://discordapp.com/invite/docusaurus',
            },
            {
              label: 'Twitter',
              href: 'https://twitter.com/docusaurus',
            },
          ],
        },
        {
          title: 'More',
          items: [
            {
              label: 'Blog',
              to: '/blog',
            },
            {
              label: 'GitHub',
              href: 'https://github.com/nida1khurram/hack-Gemini/tree/main',
            },
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} Physical AI & Humanoid Robotics. Created by Nida Khurram.`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
    colorMode: {
      defaultMode: 'dark',
      disableSwitch: false,
      respectPrefersColorScheme: true,
    },
  } satisfies Preset.ThemeConfig,
};

export default config;