import { Award } from 'lucide-react';

const credentials = [
  ['Data and Business Analytics', 'Naresh Institute of Technology'],
  ['SQL (Basic)', 'HackerRank'],
  ['GenAI-Powered Data Analytics Job Simulation', 'Tata via Forage'],
  ['Python Bootcamp', 'LetsUpgrade'],
  ['Artificial Intelligence Fundamentals', 'IBM SkillsBuild'],
];

const Certifications = () => (
  <section id="certifications" className="py-16 sm:py-20 lg:py-24 bg-muted/30">
    <div className="container mx-auto px-4 sm:px-6">
      <div className="max-w-5xl mx-auto">
        <div className="flex items-center gap-3 mb-10 sm:mb-16 justify-center sm:justify-start">
          <div className="w-8 h-1 bg-primary rounded-full" />
          <h2 className="text-xl sm:text-2xl md:text-3xl font-bold uppercase tracking-wide">
            Certifications &amp; Training
          </h2>
        </div>
        <ul className="grid sm:grid-cols-2 gap-4 sm:gap-6">
          {credentials.map(([title, issuer]) => (
            <li key={title} className="flex items-center gap-4 p-5 sm:p-6 rounded-2xl bg-card border border-border">
              <div className="p-3 rounded-xl bg-primary/10 text-primary"><Award size={22} aria-hidden /></div>
              <div>
                <h3 className="font-semibold sm:text-lg">{title}</h3>
                <p className="text-sm text-muted-foreground mt-1">{issuer}</p>
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  </section>
);

export default Certifications;
