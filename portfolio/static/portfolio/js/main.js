// Mobile nav
function openNav(){ 
  document.getElementById('mobileNav').classList.add('open'); 
  document.body.style.overflow = 'hidden';
}
function closeNav(){ 
  document.getElementById('mobileNav').classList.remove('open'); 
  document.body.style.overflow = '';
}

// Scroll reveal
const reveals = document.querySelectorAll('.reveal');
const observer = new IntersectionObserver((entries) => {
  entries.forEach(e => { 
    if(e.isIntersecting) e.target.classList.add('visible'); 
  });
}, { threshold: 0.1 });
reveals.forEach(el => observer.observe(el));

// Close mobile nav on link click
document.querySelectorAll('.mobile-nav a').forEach(link => {
  link.addEventListener('click', closeNav);
});