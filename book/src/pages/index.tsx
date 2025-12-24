import type { ReactNode } from 'react';
import clsx from 'clsx';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import Heading from '@theme/Heading';

import styles from './index.module.css';

function HomepageHeader() {
  const { siteConfig } = useDocusaurusContext();

  return (
    <header className={styles.heroBanner}>
      <div className={styles.heroInner}>
        {/* Left content */}
        <div className={styles.heroText}>
          <Heading as="h1" className={styles.heroTitle}>
            Physical AI & <br /> Humanoid Robotics
          </Heading>

          <p className={styles.heroSubtitle}>
            Welcome to the cutting edge of artificial intelligence and robotics! This book explores the fascinating convergence of Physical AI and Humanoid Robotics, delving into how intelligent machines can perceive, understand, and interact with the physical world. As AI capabilities rapidly advance, the dream of intelligent robots capable of performing complex tasks in human environments is becoming a reality.
          </p>
        </div>

        {/* Right image */}
        <div className={styles.heroImageWrapper}>
          <img
            src="/img/ai-robot-png.png"
            alt="Humanoid Robot"
            className={styles.heroImage}
          />
        </div>
      </div>
    </header>
  );
}

export default function Home(): ReactNode {
  const { siteConfig } = useDocusaurusContext();

  return (
    <Layout
      title={siteConfig.title}
      description="Physical AI & Humanoid Robotics documentation">
      <HomepageHeader />
      <main>
        <HomepageFeatures />
      </main>
    </Layout>
  );
}
