import React from 'react';

interface OperatorLogoProps {
  variant?: 'white' | 'red';
  size?: 'sm' | 'md' | 'lg' | 'xl';
  showSubtitle?: boolean;
}

// Authentic Philippine Traditional Modern Jeepney Vector Icon (Exact match to Driver and Commuter)
export const OperatorVanIcon: React.FC<{ className?: string; color?: string; cutoutColor?: string }> = ({
  className = 'w-9 h-8',
}) => {
  return (
    <svg
      viewBox="0 0 44 40"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      className={className}
    >
      <ellipse cx="22" cy="37" rx="16" ry="2.5" fill="#000000" fillOpacity="0.28" />
      <rect x="5" y="27" width="5.5" height="10" rx="2" fill="#1E293B" />
      <rect x="33.5" y="27" width="5.5" height="10" rx="2" fill="#1E293B" />
      <path d="M7 17C7 15 8.5 13.5 10.5 13.5H33.5C35.5 13.5 37 15 37 17V29C37 30 36 31 35 31H9C8 31 7 30 7 29V17Z" fill="#800020" />
      <path d="M5 11C5 9.5 7 8.5 9 8.5H35C37 8.5 39 9.5 39 11V14.5H5V11Z" fill="#E2E8F0" stroke="#94A3B8" strokeWidth="0.8" />
      <path d="M8 8.5C8 7 10 6 12 6H32C34 6 36 7 36 8.5H8Z" fill="#800020" />
      <circle cx="22" cy="4.5" r="1.5" fill="#F59E0B" />
      <path d="M21.5 6V4.5H22.5V6H21.5Z" fill="#D97706" />
      <path d="M4.5 13.5H39.5L37.5 16H6.5L4.5 13.5Z" fill="#CBD5E1" stroke="#64748B" strokeWidth="0.6" />
      <rect x="9.5" y="15.5" width="11" height="7.5" rx="1.2" fill="#38BDF8" fillOpacity="0.85" stroke="#334155" strokeWidth="0.8" />
      <rect x="23.5" y="15.5" width="11" height="7.5" rx="1.2" fill="#38BDF8" fillOpacity="0.85" stroke="#334155" strokeWidth="0.8" />
      <path d="M11 16.5L16 16.5L13 22H11V16.5Z" fill="white" fillOpacity="0.45" />
      <path d="M25 16.5L30 16.5L27 22H25V16.5Z" fill="white" fillOpacity="0.45" />
      <path d="M10.5 23H33.5V29C33.5 30 32.5 30.5 31.5 30.5H12.5C11.5 30.5 10.5 30 10.5 29V23Z" fill="#F8FAFC" stroke="#94A3B8" strokeWidth="0.8" />
      <line x1="16.5" y1="24.5" x2="16.5" y2="29" stroke="#64748B" strokeWidth="1.2" strokeLinecap="round" />
      <line x1="22" y1="24.5" x2="22" y2="29" stroke="#64748B" strokeWidth="1.5" strokeLinecap="round" />
      <line x1="27.5" y1="24.5" x2="27.5" y2="29" stroke="#64748B" strokeWidth="1.2" strokeLinecap="round" />
      <circle cx="8.5" cy="25" r="2.5" fill="#FEF08A" stroke="#CBD5E1" strokeWidth="0.9" />
      <circle cx="35.5" cy="25" r="2.5" fill="#FEF08A" stroke="#CBD5E1" strokeWidth="0.9" />
      <circle cx="6.5" cy="22.5" r="1.3" fill="#F59E0B" />
      <circle cx="37.5" cy="22.5" r="1.3" fill="#F59E0B" />
      <rect x="6" y="30" width="32" height="3" rx="1.5" fill="#E2E8F0" stroke="#64748B" strokeWidth="0.9" />
    </svg>
  );
};

export const OperatorLogo: React.FC<OperatorLogoProps> = ({
  variant = 'red',
  size = 'md',
  showSubtitle = true,
}) => {
  const isWhite = variant === 'white';

  const sizeClasses = {
    sm: { icon: 'w-7 h-7', title: 'text-base', sub: 'text-[9px]' },
    md: { icon: 'w-10 h-10', title: 'text-xl', sub: 'text-[11px]' },
    lg: { icon: 'w-14 h-14', title: 'text-2xl', sub: 'text-xs' },
    xl: { icon: 'w-20 h-20', title: 'text-3xl', sub: 'text-sm' },
  }[size];

  return (
    <div className="flex flex-col items-center select-none">
      <OperatorVanIcon className={sizeClasses.icon} />
      <span
        className={`font-bold tracking-tight ${sizeClasses.title} ${
          isWhite ? 'text-white' : 'text-[#800020]'
        }`}
      >
        FlowJeep
      </span>
      {showSubtitle && (
        <span
          className={`font-medium tracking-wide uppercase mt-0.5 ${sizeClasses.sub} ${
            isWhite ? 'text-white/80' : 'text-slate-500'
          }`}
        >
          Operator Portal
        </span>
      )}
    </div>
  );
};
