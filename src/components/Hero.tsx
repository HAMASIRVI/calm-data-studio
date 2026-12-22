import { Button } from '@/components/ui/button';
import { ArrowDown, Github, Linkedin, Mail, BarChart3, Users, PieChart, Database, Lightbulb, TrendingUp, Target, Brain } from 'lucide-react';

const Hero = () => {
  const socialLinks = [
    { icon: Github, href: 'https://github.com/HAMASIRVI', label: 'GitHub' },
    { icon: Linkedin, href: 'https://www.linkedin.com/in/ganesh-sirvi/', label: 'LinkedIn' },
    { icon: Mail, href: 'mailto:ganeshsirvi600@gmail.com', label: 'Email' },
  ];

  return (
    <section className="min-h-screen flex items-center justify-center relative overflow-hidden bg-hero-gradient">
      {/* Floating decorative elements */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-1/4 left-1/6 w-32 sm:w-48 md:w-64 h-32 sm:h-48 md:h-64 bg-primary/5 rounded-full blur-3xl animate-float" />
        <div
          className="absolute bottom-1/4 right-1/6 w-48 sm:w-64 md:w-96 h-48 sm:h-64 md:h-96 bg-accent/5 rounded-full blur-3xl animate-float"
          style={{ animationDelay: '-3s' }}
        />
      </div>

      <div className="container mx-auto px-4 sm:px-6 pt-20 pb-8">
        <div className="grid lg:grid-cols-2 gap-8 md:gap-12 lg:gap-16 items-center">
          {/* Left Column - Text Content */}
          <div className="text-center lg:text-left">
            <div className="animate-fade-up" style={{ animationDelay: '0.1s', opacity: 0 }}>
              <span className="inline-block px-3 sm:px-4 py-1.5 rounded-full border border-primary/30 text-primary text-xs sm:text-sm font-medium mb-6 sm:mb-8">
                Open to roles and internships
              </span>
            </div>

            <h1
              className="text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-bold text-foreground mb-6 sm:mb-8 leading-[1.1] tracking-tight animate-fade-up"
              style={{ animationDelay: '0.2s', opacity: 0 }}
            >
              <span className="block">Ganesh</span>
              <span className="block">Sirvi</span>
            </h1>

            <p
              className="text-base sm:text-lg md:text-xl text-muted-foreground mb-8 sm:mb-10 max-w-lg mx-auto lg:mx-0 leading-relaxed animate-fade-up"
              style={{ animationDelay: '0.3s', opacity: 0 }}
            >
              I’m a 2026 computer science graduate based in Hyderabad. I build dashboards and test predictive models to understand how customers shop and respond to offers.
            </p>

            <div className="animate-fade-up flex flex-col sm:flex-row items-center lg:items-start justify-center lg:justify-start gap-4 sm:gap-6" style={{ animationDelay: '0.4s', opacity: 0 }}>
              <Button variant="hero" size="lg" className="w-full sm:w-auto" asChild>
                <a href="#projects">Explore My Work</a>
              </Button>

              {/* Social Links */}
              <div className="flex items-center gap-3">
                {socialLinks.map((link) => (
                  <div key={link.label} className="group relative">
                    <a
                      href={link.href}
                      target={link.href.startsWith('mailto:') ? undefined : '_blank'}
                      rel={link.href.startsWith('mailto:') ? undefined : 'noopener noreferrer'}
                      className="flex items-center justify-center w-11 h-11 sm:w-12 sm:h-12 rounded-full border border-border bg-card hover:bg-secondary transition-all duration-200 touch-manipulation"
                      aria-label={link.label}
                    >
                      <link.icon
                        size={20}
                        strokeWidth={2}
                        className="text-foreground group-hover:scale-110 duration-200 group-hover:text-primary transition-all sm:w-[22px] sm:h-[22px]"
                      />
                    </a>
                    <span className="absolute -top-12 left-1/2 -translate-x-1/2 z-20 origin-center scale-0 px-3 rounded-lg border border-border bg-card py-2 text-sm font-bold shadow-md transition-all duration-300 ease-in-out group-hover:scale-100 whitespace-nowrap hidden sm:block">
                      {link.label}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Right Column - Analytics Cards */}
          <div className="hidden lg:flex flex-col gap-4 animate-fade-up" style={{ animationDelay: '0.5s', opacity: 0 }}>
            {/* Areas of Focus Card */}
            <div className="bg-card rounded-2xl p-6 shadow-soft border border-border">
              <div className="flex items-center gap-2 mb-6">
                <div className="w-2 h-2 rounded-full bg-primary animate-pulse" />
                <span className="text-sm font-medium text-foreground">Areas of Focus</span>
              </div>

              <div className="space-y-4">
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-lg bg-primary/10 flex items-center justify-center">
                    <Database size={16} className="text-primary" />
                  </div>
                  <span className="text-sm text-foreground">Data Cleaning & EDA</span>
                </div>
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-lg bg-primary/10 flex items-center justify-center">
                    <Users size={16} className="text-primary" />
                  </div>
                  <span className="text-sm text-foreground">Customer Segmentation (RFM)</span>
                </div>
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-lg bg-primary/10 flex items-center justify-center">
                    <BarChart3 size={16} className="text-primary" />
                  </div>
                  <span className="text-sm text-foreground">Power BI Dashboards</span>
                </div>
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-lg bg-primary/10 flex items-center justify-center">
                    <PieChart size={16} className="text-primary" />
                  </div>
                  <span className="text-sm text-foreground">Predictive Modeling</span>
                </div>
              </div>
            </div>

            {/* Traffic Overview Card */}
            {/* Roles I’m Seeking Card */}
            <div className="bg-card rounded-2xl p-6 shadow-soft border border-border">
              <div className="flex items-center justify-between mb-6">
                <div className="flex items-center gap-2">
                  <Lightbulb size={16} className="text-primary" />
                  <span className="text-sm font-medium text-foreground">Roles I’m Seeking</span>
                </div>
              </div>

              <div className="space-y-4">
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-lg bg-accent/10 flex items-center justify-center">
                    <Target size={16} className="text-accent" />
                  </div>
                  <span className="text-sm text-foreground">Data Analyst</span>
                </div>
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-lg bg-accent/10 flex items-center justify-center">
                    <TrendingUp size={16} className="text-accent" />
                  </div>
                  <span className="text-sm text-foreground">Business Analyst</span>
                </div>
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-lg bg-accent/10 flex items-center justify-center">
                    <Brain size={16} className="text-accent" />
                  </div>
                  <span className="text-sm text-foreground">Data Science Intern</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Scroll indicator */}
        <div
          className="mt-8 sm:mt-12 lg:mt-16 text-center lg:text-left animate-fade-up"
          style={{ animationDelay: '0.6s', opacity: 0 }}
        >
          <a
            href="#about"
            className="inline-flex items-center gap-2 text-muted-foreground hover:text-foreground transition-colors touch-manipulation py-2"
          >
            <span className="text-sm">Scroll to explore</span>
            <ArrowDown size={16} className="animate-bounce" />
          </a>
        </div>
      </div>
    </section>
  );
};

export default Hero;
