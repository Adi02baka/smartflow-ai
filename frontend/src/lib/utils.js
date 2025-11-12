/**
 * Utility function to merge classNames
 * Similar to clsx or tailwind-merge
 */
export function cn(...classes) {
  return classes.filter(Boolean).join(' ');
}

