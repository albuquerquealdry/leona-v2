interface PageHeaderProps {
  title: string;
  subtitle?: string;
}

export function PageHeader({ title, subtitle }: PageHeaderProps) {
  return (
    <div className="pb-12 md:pb-16">
      <h1 className="text-heading-xl text-foreground">{title}</h1>
      {subtitle && (
        <p className="text-body-lg text-muted-foreground mt-3 max-w-xl">
          {subtitle}
        </p>
      )}
    </div>
  );
}