import { useState } from 'react';
import { ExternalLink, Github, BarChart3, TrendingUp } from 'lucide-react';

const Projects = () => {
  const projects = [
    {
      title: 'Customer Segmentation & Sales Analytics Dashboard',
      description:
        'I grouped 4,338 customers by purchase history. The largest group, “Needs Attention,” included 1,427 frequent buyers who hadn’t ordered recently.',
      details: [
        'Removed returns and records with missing customer IDs.',
        'Scored customers by recency, frequency and total spend (RFM).',
        'Recommended a win-back offer for the “Needs Attention” group.',
      ],
      tags: ['Python', 'Pandas', 'Plotly', 'RFM'],
      icon: BarChart3,
      color: 'primary',
      github: 'https://github.com/HAMASIRVI/Customer-Segmentation-Analysis',
      live: 'https://rfm-analysis-dashboard-live.netlify.app/',
    },
    {
      title: 'Personal Loan Offer Acceptance',
      description:
        'I compared four models on 5,000 customer records to predict who would accept a personal loan offer. On 1,000 test records, XGBoost identified 92 of the 96 customers who accepted.',
      details: [
        'Only 9.6% of customers accepted the offer, so I compared precision and recall alongside accuracy.',
        'Try a fictional profile to see how the response score changes.',
      ],
      tags: ['B.Tech Project', 'Python', 'Streamlit', 'XGBoost'],
      icon: TrendingUp,
      color: 'accent',
      github: 'https://github.com/HAMASIRVI/calm-data-studio/tree/main/public/loan',
      live: '/loan/',
    },
  ];

  const [hoveredIndex, setHoveredIndex] = useState<number | null>(null);

  return (
    <section id="projects" className="py-16 sm:py-20 lg:py-24 bg-background">
      <div className="container mx-auto px-4 sm:px-6">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-10 sm:mb-16">
            <h2 className="text-2xl sm:text-3xl md:text-4xl font-bold text-foreground mb-3 sm:mb-4">
              Featured Projects
            </h2>
            <div className="w-12 sm:w-16 h-1 bg-gradient-to-r from-primary to-accent mx-auto rounded-full" />
            <p className="text-sm sm:text-base text-muted-foreground mt-3 sm:mt-4 max-w-2xl mx-auto px-4">
              How customers shop and how they respond to bank offers.
            </p>
          </div>

          <div className="grid sm:grid-cols-2 gap-4 sm:gap-6 items-stretch">
            {projects.map((project, index) => {
              const isHovered = hoveredIndex === index;
              return (
                <div
                  key={project.title}
                  className={`relative overflow-hidden p-4 sm:p-5 md:p-6 rounded-xl sm:rounded-2xl bg-card border border-border transition-transform duration-300 ease-out cursor-pointer transform-gpu will-change-transform h-full min-h-[280px] sm:min-h-[320px] md:min-h-[360px] ${
                    isHovered
                      ? 'md:scale-[1.03] shadow-2xl z-20 border-primary/50'
                      : 'hover:shadow-md'
                  }`}
                  onMouseEnter={() => setHoveredIndex(index)}
                  onMouseLeave={() => setHoveredIndex(null)}
                  onTouchStart={() => setHoveredIndex(index)}
                >
                  <div className="flex items-start justify-between mb-3 sm:mb-4">
                    <div
                      className={`p-2 sm:p-3 rounded-lg sm:rounded-xl transition-transform duration-300 ${
                        isHovered ? 'scale-110' : ''
                      } ${
                        project.color === 'primary'
                          ? 'bg-primary/10 text-primary'
                          : 'bg-accent/10 text-accent'
                      }`}
                    >
                      <project.icon size={20} className="sm:w-6 sm:h-6" />
                    </div>
                    <div
                      className={`flex gap-1.5 sm:gap-2 transition-opacity duration-300 ${
                        isHovered ? 'opacity-100' : 'opacity-80 focus-within:opacity-100'
                      }`}
                    >
                      {project.github && (
                        <a
                          href={project.github}
                          aria-label={`View ${project.title} code on GitHub`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-1 p-2 rounded-lg hover:bg-secondary transition-colors touch-manipulation"
                        >
                          <Github size={16} className="text-muted-foreground sm:w-[18px] sm:h-[18px]" />
                        </a>
                      )}
                      {project.live && (
                        <a
                          href={project.live}
                          aria-label={`Open ${project.title} demo`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-1 p-2 rounded-lg hover:bg-secondary transition-colors touch-manipulation"
                        >
                          <span className="text-xs font-semibold text-primary">Live demo</span>
                          <ExternalLink size={16} className="text-muted-foreground sm:w-[18px] sm:h-[18px]" />
                        </a>
                      )}
                    </div>
                  </div>

                  <h3
                    className={`text-base sm:text-lg md:text-xl font-semibold mb-2 transition-colors duration-300 ${
                      isHovered ? 'text-primary' : 'text-foreground'
                    }`}
                  >
                    {project.title}
                  </h3>
                  <p className="text-sm sm:text-base text-muted-foreground mb-3 sm:mb-4 leading-relaxed">
                    {project.description}
                  </p>

                  {/* Overlay details - hidden on mobile for cleaner UX */}
                  {project.details && project.details.length > 0 && (
                    <div
                      className={`pointer-events-none absolute inset-x-0 bottom-0 px-3 sm:px-4 pb-3 sm:pb-4 transition-all duration-300 hidden md:block ${
                        isHovered
                          ? 'opacity-100 translate-y-0'
                          : 'opacity-0 translate-y-2'
                      }`}
                      aria-hidden={!isHovered}
                    >
                      <div className="rounded-xl sm:rounded-2xl bg-card/95 backdrop-blur border border-border shadow-soft p-3 sm:p-4">
                        <ul className="space-y-2 sm:space-y-3">
                          {project.details.map((detail, idx) => (
                            <li key={idx} className="flex gap-2 sm:gap-3 text-xs sm:text-sm text-muted-foreground">
                              <span className="mt-1.5 h-1 w-1 sm:h-1.5 sm:w-1.5 rounded-full bg-primary shrink-0" />
                              <span className="leading-relaxed">{detail}</span>
                            </li>
                          ))}
                        </ul>
                      </div>
                    </div>
                  )}

                  <div className="flex flex-wrap gap-1.5 sm:gap-2">
                    {project.tags.map((tag) => (
                      <span
                        key={tag}
                        className={`px-2 sm:px-3 py-0.5 sm:py-1 text-[10px] sm:text-xs font-medium rounded-full transition-colors duration-300 ${
                          isHovered
                            ? 'bg-primary/10 text-primary'
                            : 'bg-secondary text-secondary-foreground'
                        }`}
                      >
                        {tag}
                      </span>
                    ))}
                  </div>
                </div>
              );
            })}
          </div>

        </div>
      </div>
    </section>
  );
};

export default Projects;
