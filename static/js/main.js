// Medical Website JavaScript
document.addEventListener("DOMContentLoaded", () => {
  // Smooth scrolling for anchor links
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener("click", function (e) {
      e.preventDefault()
      const target = document.querySelector(this.getAttribute("href"))
      if (target) {
        target.scrollIntoView({
          behavior: "smooth",
          block: "start",
        })
      }
    })
  })

  // Navbar scroll effect
  const navbar = document.querySelector(".navbar")
  if (navbar) {
    window.addEventListener("scroll", () => {
      if (window.scrollY > 50) {
        navbar.classList.add("scrolled")
      } else {
        navbar.classList.remove("scrolled")
      }
    })
  }

  // Form validation and submission
  const contactForms = document.querySelectorAll(".contact-form")
  contactForms.forEach((form) => {
    form.addEventListener("submit", function (e) {
      if (!validateForm(this)) {
        e.preventDefault()
      }
    })
  })

  // Portfolio lightbox
  const portfolioItems = document.querySelectorAll(".portfolio-item")
  portfolioItems.forEach((item) => {
    item.addEventListener("click", function () {
      const img = this.querySelector("img")
      if (img) {
        openLightbox(img.src, img.alt)
      }
    })
  })

  // Service inquiry modal - handled by individual templates

  // Newsletter subscription
  const newsletterForms = document.querySelectorAll(".newsletter-form")
  newsletterForms.forEach((form) => {
    form.addEventListener("submit", function (e) {
      e.preventDefault()
      subscribeNewsletter(this)
    })
  })

  // Back to top button
  createBackToTopButton()

  // Lazy loading for images
  if ("IntersectionObserver" in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const img = entry.target
          img.src = img.dataset.src
          img.classList.remove("lazy")
          imageObserver.unobserve(img)
        }
      })
    })

    document.querySelectorAll("img[data-src]").forEach((img) => {
      imageObserver.observe(img)
    })
  }
})

// Form validation
function validateForm(form) {
  let isValid = true
  const requiredFields = form.querySelectorAll("[required]")

  requiredFields.forEach((field) => {
    if (!field.value.trim()) {
      showFieldError(field, "This field is required")
      isValid = false
    } else {
      clearFieldError(field)
    }
  })

  // Email validation
  const emailFields = form.querySelectorAll('input[type="email"]')
  emailFields.forEach((field) => {
    if (field.value && !isValidEmail(field.value)) {
      showFieldError(field, "Please enter a valid email address")
      isValid = false
    }
  })

  // Phone validation
  const phoneFields = form.querySelectorAll('input[type="tel"]')
  phoneFields.forEach((field) => {
    if (field.value && !isValidPhone(field.value)) {
      showFieldError(field, "Please enter a valid phone number")
      isValid = false
    }
  })

  return isValid
}

function showFieldError(field, message) {
  clearFieldError(field)
  field.classList.add("is-invalid")
  const errorDiv = document.createElement("div")
  errorDiv.className = "invalid-feedback"
  errorDiv.textContent = message
  field.parentNode.appendChild(errorDiv)
}

function clearFieldError(field) {
  field.classList.remove("is-invalid")
  const errorDiv = field.parentNode.querySelector(".invalid-feedback")
  if (errorDiv) {
    errorDiv.remove()
  }
}

function isValidEmail(email) {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  return emailRegex.test(email)
}

function isValidPhone(phone) {
  const phoneRegex = /^[+]?[1-9][\d]{0,15}$/
  return phoneRegex.test(phone.replace(/\s/g, ""))
}

// Lightbox functionality
function openLightbox(src, alt) {
  const lightbox = document.createElement("div")
  lightbox.className = "lightbox"
  lightbox.innerHTML = `
        <div class="lightbox-content">
            <span class="lightbox-close">&times;</span>
            <img src="${src}" alt="${alt}" class="lightbox-image">
            <div class="lightbox-caption">${alt}</div>
        </div>
    `

  document.body.appendChild(lightbox)
  document.body.style.overflow = "hidden"

  // Close lightbox
  lightbox.addEventListener("click", (e) => {
    if (e.target === lightbox || e.target.classList.contains("lightbox-close")) {
      closeLightbox(lightbox)
    }
  })

  // ESC key to close
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      closeLightbox(lightbox)
    }
  })
}

function closeLightbox(lightbox) {
  document.body.removeChild(lightbox)
  document.body.style.overflow = ""
}

// Service inquiry - handled by individual templates

// Newsletter subscription
function subscribeNewsletter(form) {
  const formData = new FormData(form)
  const submitButton = form.querySelector('button[type="submit"]')
  const originalText = submitButton.textContent

  submitButton.disabled = true
  submitButton.innerHTML = '<span class="loading"></span> Subscribing...'

  fetch("/blog/newsletter/subscribe/", {
    method: "POST",
    body: formData,
    headers: {
      "X-CSRFToken": getCookie("csrftoken"),
    },
  })
    .then((response) => response.json())
    .then((data) => {
      if (data.success) {
        showNotification(data.message, "success")
        form.reset()
      } else {
        showNotification(data.message, "error")
      }
    })
    .catch((error) => {
      showNotification("An error occurred. Please try again.", "error")
    })
    .finally(() => {
      submitButton.disabled = false
      submitButton.textContent = originalText
    })
}

// Back to top button
function createBackToTopButton() {
  const backToTop = document.createElement("button")
  backToTop.className = "back-to-top"
  backToTop.innerHTML = '<i class="fas fa-angle-up"></i>' // Font Awesome icon
  backToTop.setAttribute("aria-label", "Back to top")
  document.body.appendChild(backToTop)

  window.addEventListener("scroll", () => {
    if (window.scrollY > 300) {
      backToTop.classList.add("show")
    } else {
      backToTop.classList.remove("show")
    }
  })

  backToTop.addEventListener("click", () => {
    window.scrollTo({
      top: 0,
      behavior: "smooth",
    })
  })
}

// Utility functions
function getCookie(name) {
  let cookieValue = null
  if (document.cookie && document.cookie !== "") {
    const cookies = document.cookie.split(";")
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim()
      if (cookie.substring(0, name.length + 1) === name + "=") {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1))
        break
      }
    }
  }
  return cookieValue
}

function showNotification(message, type = "info") {
  const notification = document.createElement("div")
  notification.className = `notification notification-${type}`
  notification.textContent = message

  document.body.appendChild(notification)

  setTimeout(() => {
    notification.classList.add("show")
  }, 100)

  setTimeout(() => {
    notification.classList.remove("show")
    setTimeout(() => {
      document.body.removeChild(notification)
    }, 300)
  }, 5000)
}

// Add CSS for dynamic elements
const dynamicStyles = `
    .lightbox {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.9);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 9999;
    }
    
    .lightbox-content {
        position: relative;
        max-width: 90%;
        max-height: 90%;
    }
    
    .lightbox-close {
        position: absolute;
        top: -40px;
        right: 0;
        color: white;
        font-size: 30px;
        cursor: pointer;
    }
    
    .lightbox-image {
        max-width: 100%;
        max-height: 100%;
        object-fit: contain;
    }
    
    .lightbox-caption {
        color: white;
        text-align: center;
        margin-top: 10px;
    }
    
    /* İşıq rejimi */
.back-to-top {
    font-size: 20px;
    width: 50px;
    height: 50px;
    display: flex;
    align-items: center;
    justify-content: center;
    position: fixed;
    bottom: 40px;
    right: 20px;
    z-index: 999;
    border-radius: 50%;
    background-color: #e3f2fd;
    color: #1d4ed8;            
    opacity: 0;
    visibility: hidden;
    cursor: pointer;
    transition: all 0.3s ease-in-out;
    border: none;
    outline: none;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);

    /* Burada float animasiya var */
    animation: float 2s ease-in-out infinite;
}

.back-to-top.show {
    opacity: 1;
    visibility: visible;
}

.back-to-top:hover {
    background-color: #1d4ed8;
    color: #fff;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
    border: none;
}

/* Animasiya – durduğu yerdə yuxarı-aşağı qalxır */
@keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-8px); } /* yuxarı qalxır */
}

/* Qaranlıq rejim */
body.dark .back-to-top {
    background-color: #2a3a5c;
    color: #a3d8f4;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.6);

    /* animasiya qaranlıq rejimdə də işləyir */
    animation: float 2s ease-in-out infinite;
}

body.dark .back-to-top:hover {
    background-color: #4a5c9c;
    color: #fff;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.8);
}

    .notification {
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        border-radius: 8px;
        color: white;
        font-weight: 500;
        transform: translateX(100%);
        transition: transform 0.3s ease;
        z-index: 9999;
    }
    
    .notification.show {
        transform: translateX(0);
    }
    
    .notification-success {
        background: #10b981;
    }
    
    .notification-error {
        background: #ef4444;
    }
    
    .notification-info {
        background: #3b82f6;
    }
    
    .navbar.scrolled {
        background: rgba(255, 255, 255, 0.95) !important;
        backdrop-filter: blur(10px);
    }
`

// Inject dynamic styles
const styleSheet = document.createElement("style")
styleSheet.textContent = dynamicStyles
document.head.appendChild(styleSheet)
