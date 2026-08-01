/**
 * Animates the two circles on the results page so they slide together
 * (or stay apart) based on the compatibility score. Higher score =
 * more overlap.
 */
function animateVenn(svg) {
  if (!svg) return;

  const score = parseFloat(svg.dataset.score) || 0;
  const circleA = svg.querySelector('#circle-a');
  const circleB = svg.querySelector('#circle-b');
  if (!circleA || !circleB) return;

  const center = 210;
  const maxSeparation = 130; // how far apart the circles start, at score 0
  const separation = maxSeparation * (1 - score / 100);

  // Start pulled apart, then transition inward to the final positions.
  circleA.setAttribute('cx', center - maxSeparation);
  circleB.setAttribute('cx', center + maxSeparation);

  circleA.style.transition = 'cx 0.9s cubic-bezier(0.22, 1, 0.36, 1)';
  circleB.style.transition = 'cx 0.9s cubic-bezier(0.22, 1, 0.36, 1)';

  requestAnimationFrame(() => {
    setTimeout(() => {
      circleA.setAttribute('cx', center - separation / 2 - 40);
      circleB.setAttribute('cx', center + separation / 2 + 40);
    }, 80);
  });
}

/**
 * On the quiz page, reflect the names typed into the two name fields
 * onto the "A"/"B" scale-owner labels so the form feels personalized.
 */
document.addEventListener('DOMContentLoaded', () => {
  const nameA = document.getElementById('name_a');
  const nameB = document.getElementById('name_b');
  if (!nameA || !nameB) return;

  const ownersA = document.querySelectorAll('.owner-a');
  const ownersB = document.querySelectorAll('.owner-b');

  const shortLabel = (value, fallback) => {
    const trimmed = value.trim();
    if (!trimmed) return fallback;
    return trimmed.length > 8 ? trimmed.slice(0, 7) + '…' : trimmed;
  };

  nameA.addEventListener('input', () => {
    const label = shortLabel(nameA.value, 'A');
    ownersA.forEach((el) => (el.textContent = label));
  });

  nameB.addEventListener('input', () => {
    const label = shortLabel(nameB.value, 'B');
    ownersB.forEach((el) => (el.textContent = label));
  });
});
