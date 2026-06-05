// main.js
document.addEventListener('DOMContentLoaded', () => {

  // 移动端菜单切换
  const menuToggle = document.getElementById('menuToggle')
  const mobileMenu = document.getElementById('mobileMenu')

  if (menuToggle && mobileMenu) {
    menuToggle.addEventListener('click', () => {
      mobileMenu.classList.toggle('open')
      menuToggle.textContent = mobileMenu.classList.contains('open') ? '✕' : '☰'
    })

    // 点击链接后关闭菜单
    mobileMenu.querySelectorAll('.mobile-link').forEach(link => {
      link.addEventListener('click', () => {
        mobileMenu.classList.remove('open')
        menuToggle.textContent = '☰'
      })
    })
  }

  // 滚动时导航栏效果
  const header = document.querySelector('.header')
  let lastScroll = 0

  window.addEventListener('scroll', () => {
    const currentScroll = window.scrollY
    if (currentScroll > 100) {
      header.style.boxShadow = '0 2px 20px rgba(0,0,0,0.06)'
    } else {
      header.style.boxShadow = 'none'
    }
    lastScroll = currentScroll
  })

  // 统计数字滚动动画
  const statNumbers = document.querySelectorAll('.stat-number')
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1'
        entry.target.style.transform = 'translateY(0)'
      }
    })
  }, { threshold: 0.5 })

  statNumbers.forEach(el => {
    el.style.opacity = '0'
    el.style.transform = 'translateY(20px)'
    el.style.transition = 'all 0.6s ease'
    observer.observe(el)
  })

  // 卡片淡入动画
  const cards = document.querySelectorAll('.service-card, .advantage-card, .case-card, .step')
  const cardObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1'
        entry.target.style.transform = 'translateY(0)'
      }
    })
  }, { threshold: 0.1 })

  cards.forEach((el, i) => {
    el.style.opacity = '0'
    el.style.transform = 'translateY(30px)'
    el.style.transition = `all 0.6s ease ${i * 0.1}s`
    cardObserver.observe(el)
  })

  // 视频播放切换（首页悬停播放）
  window.togglePlay = function(btn) {
    const video = btn.previousElementSibling
    if (video.paused) {
      video.play()
      btn.textContent = '❚❚'
      btn.style.opacity = '0'
    } else {
      video.pause()
      btn.textContent = '▶'
      btn.style.opacity = '1'
    }
  }

})
