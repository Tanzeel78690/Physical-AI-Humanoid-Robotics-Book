// import type { ReactNode } from 'react';
// import Heading from '@theme/Heading';
// import styles from './styles.module.css';

// import module1 from '@site/static/img/module1.jpg';
// import module2 from '@site/static/img/module2.jpg';
// import module3 from '@site/static/img/module3.jpg';
// import module4 from '@site/static/img/module4.jpg';

// type FeatureItem = {
//   title: string;
//   image: string;
//   description: ReactNode;
// };

// const FeatureList: FeatureItem[] = [
//   {
//     title: 'Module 1: ROS 2 Nervous System',
//     image: module1,
//     description: (
//       <>
//         Explore the core concepts of ROS 2 — the backbone of modern robotic
//         systems and distributed robot software.
//       </>
//     ),
//   },
//   {
//     title: 'Module 2: The Digital Twin',
//     image: module2,
//     description: (
//       <>
//         Learn physics-based simulation using Gazebo & Unity for humanoid
//         robotics and AI experimentation.
//       </>
//     ),
//   },
//   {
//     title: 'Module 3: The AI-Robot Brain',
//     image: module3,
//     description: (
//       <>
//         Build intelligent humanoid systems using NVIDIA Isaac and AI-driven
//         decision pipelines.
//       </>
//     ),
//   },
//   {
//     title: 'Module 4: Vision-Language-Action',
//     image: module4,
//     description: (
//       <>
//         Control robots with natural language using Vision-Language-Action (VLA)
//         models and LLMs.
//       </>
//     ),
//   },
// ];

// function Feature({ title, image, description }: FeatureItem) {
//   return (
//     <div className={styles.featureCard}>
//       <img src={image} alt={title} className={styles.featureImage} />

//       <div className={styles.featureContent}>
//         <Heading as="h3" className={styles.featureTitle}>
//           {title}
//         </Heading>
//         <p className={styles.featureDescription}>{description}</p>
//       </div>
//     </div>
//   );
// }

// export default function HomepageFeatures(): ReactNode {
//   return (
//     <section className={styles.features}>
//       <div className="container">
//         <div className={styles.featuresGrid}>
//           {FeatureList.map((props, idx) => (
//             <Feature key={idx} {...props} />
//           ))}
//         </div>
//       </div>
//     </section>
//   );
// }
import type { ReactNode } from 'react';
import Heading from '@theme/Heading';
import styles from './styles.module.css';

import module1 from '@site/static/img/module1.jpg';
import module2 from '@site/static/img/module2.jpg';
import module3 from '@site/static/img/module3.jpg';
import module4 from '@site/static/img/module4.jpg';

type FeatureItem = {
  title: string;
  image: string;
  description: ReactNode;
};

const FeatureList: FeatureItem[] = [
  {
    title: 'Module 1: ROS 2 Nervous System',
    image: module1,
    description: (
      <>
        Explore the core concepts of ROS 2 — the backbone of modern robotic
        systems and distributed robot software.
      </>
    ),
  },
  {
    title: 'Module 2: The Digital Twin',
    image: module2,
    description: (
      <>
        Learn physics-based simulation using Gazebo & Unity for humanoid
        robotics and AI experimentation.
      </>
    ),
  },
  {
    title: 'Module 3: The AI-Robot Brain',
    image: module3,
    description: (
      <>
        Build intelligent humanoid systems using NVIDIA Isaac and AI-driven
        decision pipelines.
      </>
    ),
  },
  {
    title: 'Module 4: Vision-Language-Action',
    image: module4,
    description: (
      <>
        Control robots with natural language using Vision-Language-Action (VLA)
        models and LLMs.
      </>
    ),
  },
];

function Feature({ title, image, description }: FeatureItem) {
  return (
    <div className={styles.featureCard}>
      <img src={image} alt={title} className={styles.featureImage} />

      <div className={styles.featureContent}>
        <Heading as="h3" className={styles.featureTitle}>
          {title}
        </Heading>
        <p className={styles.featureDescription}>{description}</p>
      </div>
    </div>
  );
}

export default function HomepageFeatures(): ReactNode {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className={styles.featuresGrid}>
          {FeatureList.map((props, idx) => (
            <Feature key={idx} {...props} />
          ))}
        </div>
      </div>
    </section>
  );
}
