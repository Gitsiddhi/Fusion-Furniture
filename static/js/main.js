// Main JavaScript for Furnish Fusion - Enhanced & Interactive

$(document).ready(function () {
    // Initialize all features
    initializeAnimations();
    updateCartCount();
    setupScrollEffects();
    setupInteractiveElements();
    setupParallax();
    setupImageLazyLoading();
    setupSearchFeatures();

    // Auto-hide alerts with slide animation
    setTimeout(function () {
        $('.alert').slideUp('slow', function () {
            $(this).remove();
        });
    }, 5000);

    // Confirm before deleting
    $('form[data-confirm]').on('submit', function (e) {
        if (!confirm('Are you sure you want to delete this item?')) {
            e.preventDefault();
        }
    });

    // Enhanced image preview with zoom
    $('input[type="file"]').on('change', function (e) {
        const file = e.target.files[0];
        if (file && file.type.startsWith('image/')) {
            const reader = new FileReader();
            reader.onload = function (event) {
                const preview = $('<img>')
                    .attr('src', event.target.result)
                    .addClass('img-thumbnail mt-2 hover-lift')
                    .css('max-width', '200px')
                    .css('cursor', 'pointer')
                    .on('click', function () {
                        showImageModal(event.target.result);
                    });
                $(e.target).parent().find('img').remove();
                $(e.target).parent().append(preview);
            };
            reader.readAsDataURL(file);
        }
    });

    // Smooth scroll for anchor links with offset
    $('a[href^="#"]').on('click', function (e) {
        const target = $($(this).attr('href'));
        if (target.length) {
            e.preventDefault();
            $('html, body').animate({
                scrollTop: target.offset().top - 80
            }, 800, 'swing');
        }
    });

    // Enhanced form validation
    $('form').on('submit', function (e) {
        const form = $(this)[0];
        if (form.checkValidity() === false) {
            e.preventDefault();
            e.stopPropagation();

            // Shake animation for invalid form
            $(this).addClass('shake');
            setTimeout(() => $(this).removeClass('shake'), 500);
        }
        $(form).addClass('was-validated');
    });

    // Quantity input with smooth transitions
    $('input[type="number"]').on('input', function () {
        const min = parseInt($(this).attr('min')) || 0;
        const max = parseInt($(this).attr('max')) || Infinity;
        let value = parseInt($(this).val());

        if (value < min) {
            $(this).val(min);
            $(this).addClass('border-danger');
            setTimeout(() => $(this).removeClass('border-danger'), 500);
        }
        if (value > max) {
            $(this).val(max);
            $(this).addClass('border-danger');
            setTimeout(() => $(this).removeClass('border-danger'), 500);
        }
    });

    // Live search with debounce
    $('#searchInput').on('keyup', debounce(function () {
        const query = $(this).val();
        if (query.length >= 2) {
            searchProducts(query);
        } else {
            $('#searchSuggestions').hide();
        }
    }, 300));

    // Add to cart with animation
    $('.add-to-cart-btn').on('click', function (e) {
        const btn = $(this);
        const originalText = btn.html();

        btn.html('<i class="fas fa-spinner fa-spin"></i> Adding...');
        btn.prop('disabled', true);

        // Add ripple effect
        createRipple(e, btn);

        setTimeout(function () {
            btn.html('<i class="fas fa-check"></i> Added!');
            btn.removeClass('btn-primary').addClass('btn-success');

            // Flying cart animation
            flyToCart(btn);

            setTimeout(function () {
                btn.html(originalText);
                btn.removeClass('btn-success').addClass('btn-primary');
                btn.prop('disabled', false);
            }, 1500);
        }, 800);
    });

    // Product image interactions
    $('.product-img, .product-card img').on('mouseenter', function () {
        $(this).css({
            'transform': 'scale(1.1)',
            'transition': 'transform 0.5s cubic-bezier(0.4, 0, 0.2, 1)'
        });
    }).on('mouseleave', function () {
        $(this).css('transform', 'scale(1)');
    });

    // Click to zoom product images
    $('.product-card img, .product-img').on('click', function () {
        const src = $(this).attr('src');
        showImageModal(src);
    });

    // Filter animations
    $('.filter-option, .category-card').on('click', function () {
        $(this).addClass('pulse');
        setTimeout(() => $(this).removeClass('pulse'), 600);
    });

    // Back to top button
    createBackToTopButton();
});

// Update cart count function
function updateCartCount() {
    if ($('#cart-count').length) {
        $.ajax({
            url: '/cart/count',
            method: 'GET',
            success: function (data) {
                const count = data.count || 0;
                $('#cart-count').text(count);
                if (count > 0) {
                    $('#cart-count').show().addClass('badge-pulse');
                } else {
                    $('#cart-count').hide();
                }
            },
            error: function () {
                console.log('Could not fetch cart count');
            }
        });
    }
}

// Initialize animations
function initializeAnimations() {
    // Add animation classes to elements
    $('.product-card').addClass('fade-in-up');
    $('.category-card').addClass('fade-in');
    $('.hero-section h1').addClass('fade-in-down');
}

// Setup scroll effects
function setupScrollEffects() {
    const navbar = $('.navbar');

    $(window).scroll(function () {
        if ($(this).scrollTop() > 50) {
            navbar.addClass('scrolled');
        } else {
            navbar.removeClass('scrolled');
        }
    });

    // Animate elements on scroll
    animateOnScroll();
}

// Animate elements on scroll with Intersection Observer
function animateOnScroll() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in-up');
                entry.target.style.opacity = '1';
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.product-card, .category-card, .card').forEach(el => {
        el.style.opacity = '0';
        observer.observe(el);
    });
}

// Setup interactive elements
function setupInteractiveElements() {
    // Add ripple effect to buttons
    $('.btn').on('click', function (e) {
        createRipple(e, $(this));
    });

    // Add hover effects to cards
    $('.card').on('mouseenter', function () {
        $(this).addClass('hover-lift');
    });

    // Add floating effect to icons
    $('.fa-3x').addClass('float');
}

// Create ripple effect
function createRipple(event, element) {
    const ripple = $('<span class="ripple"></span>');
    const diameter = Math.max(element.width(), element.height());
    const radius = diameter / 2;

    const offset = element.offset();
    const x = event.pageX - offset.left - radius;
    const y = event.pageY - offset.top - radius;

    ripple.css({
        width: diameter,
        height: diameter,
        left: x,
        top: y,
        position: 'absolute',
        borderRadius: '50%',
        background: 'rgba(255, 255, 255, 0.6)',
        transform: 'scale(0)',
        animation: 'ripple-effect 0.6s ease-out',
        pointerEvents: 'none'
    });

    element.css('position', 'relative').css('overflow', 'hidden');
    element.append(ripple);

    setTimeout(() => ripple.remove(), 600);
}

// Flying cart animation
function flyToCart(element) {
    const cart = $('.fa-shopping-cart').first();
    if (!cart.length) return;

    const flyingItem = $('<i class="fas fa-shopping-cart"></i>').css({
        position: 'fixed',
        left: element.offset().left,
        top: element.offset().top,
        zIndex: 9999,
        color: 'var(--primary-color)',
        fontSize: '24px',
        transition: 'all 0.8s cubic-bezier(0.4, 0, 0.2, 1)'
    });

    $('body').append(flyingItem);

    setTimeout(() => {
        flyingItem.css({
            left: cart.offset().left,
            top: cart.offset().top,
            transform: 'scale(0)',
            opacity: 0
        });

        setTimeout(() => {
            flyingItem.remove();
            updateCartCount();
            cart.addClass('bounce');
            setTimeout(() => cart.removeClass('bounce'), 600);
        }, 800);
    }, 10);
}

// Show image modal
function showImageModal(src) {
    const modal = $(`
        <div class="image-modal" style="
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.9);
            z-index: 10000;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            animation: fadeIn 0.3s ease;
        ">
            <img src="${src}" style="
                max-width: 90%;
                max-height: 90%;
                border-radius: 10px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
                animation: fadeInUp 0.4s ease;
            ">
            <button style="
                position: absolute;
                top: 20px;
                right: 20px;
                background: white;
                border: none;
                width: 40px;
                height: 40px;
                border-radius: 50%;
                cursor: pointer;
                font-size: 20px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
            ">&times;</button>
        </div>
    `);

    $('body').append(modal);
    modal.on('click', function () {
        modal.fadeOut(300, function () {
            modal.remove();
        });
    });
}

// Setup parallax effect
function setupParallax() {
    $(window).on('scroll', function () {
        const scrolled = $(this).scrollTop();
        $('.parallax').css('background-position-y', scrolled * 0.5 + 'px');
    });
}

// Lazy loading images
function setupImageLazyLoading() {
    const imageObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.add('fade-in');
                imageObserver.unobserve(img);
            }
        });
    });

    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// Search products with AJAX
function searchProducts(query) {
    const suggestions = $('#searchSuggestions');

    if (!suggestions.length) {
        const dropdown = $('<div id="searchSuggestions" class="position-absolute bg-white shadow-lg rounded mt-1 w-100" style="z-index: 1000; max-height: 300px; overflow-y: auto;"></div>');
        $('#searchInput').parent().css('position', 'relative').append(dropdown);
    }

    // Simulate AJAX search (replace with actual endpoint)
    showLoading();
    setTimeout(() => {
        hideLoading();
        const results = `
            <div class="p-2 hover-lift cursor-pointer border-bottom">
                <i class="fas fa-search text-muted"></i> ${query}
            </div>
        `;
        $('#searchSuggestions').html(results).show();
    }, 300);
}

// Setup search features
function setupSearchFeatures() {
    // Hide suggestions when clicking outside
    $(document).on('click', function (e) {
        if (!$(e.target).closest('#searchInput, #searchSuggestions').length) {
            $('#searchSuggestions').hide();
        }
    });
}

// Create back to top button
function createBackToTopButton() {
    const backToTop = $(`
        <button id="backToTop" style="
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
            color: white;
            border: none;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            display: none;
            z-index: 1000;
            transition: all 0.3s ease;
        ">
            <i class="fas fa-arrow-up"></i>
        </button>
    `);

    $('body').append(backToTop);

    $(window).scroll(function () {
        if ($(this).scrollTop() > 300) {
            backToTop.fadeIn();
        } else {
            backToTop.fadeOut();
        }
    });

    backToTop.on('click', function () {
        $('html, body').animate({ scrollTop: 0 }, 800);
    });

    backToTop.on('mouseenter', function () {
        $(this).css('transform', 'scale(1.1)');
    }).on('mouseleave', function () {
        $(this).css('transform', 'scale(1)');
    });
}

// Debounce function for search
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Price formatter
function formatPrice(price) {
    return '₹' + parseFloat(price).toFixed(2).replace(/\d(?=(\d{3})+\.)/g, '$&,');
}

// Show loading indicator
function showLoading() {
    const loader = `
        <div id="loading-overlay" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; 
             background: rgba(0,0,0,0.5); z-index: 9999; display: flex; align-items: center; justify-content: center;">
            <div class="spinner-border text-light" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
        </div>
    `;
    $('body').append(loader);
}

// Hide loading indicator
function hideLoading() {
    $('#loading-overlay').remove();
}

// Toast notification
function showToast(message, type = 'info') {
    const toastClass = type === 'success' ? 'bg-success' :
        type === 'error' ? 'bg-danger' :
            type === 'warning' ? 'bg-warning' : 'bg-info';

    const toast = `
        <div class="position-fixed bottom-0 end-0 p-3" style="z-index: 11">
            <div class="toast show ${toastClass} text-white" role="alert">
                <div class="toast-body">
                    ${message}
                </div>
            </div>
        </div>
    `;

    $('body').append(toast);
    setTimeout(function () {
        $('.toast').fadeOut('slow', function () {
            $(this).parent().remove();
        });
    }, 3000);
}

// Export functions for use in other scripts
window.furnishFusion = {
    updateCartCount,
    showLoading,
    hideLoading,
    showToast,
    formatPrice
};
// Interactive Color Effects
// Add dynamic hover color effects
function addDynamicColorEffects() {
    // Color pulse effect on buttons
    $('.btn').each(function () {
        $(this).on('mouseenter', function () {
            const hue = Math.random() * 360;
            $(this).css('filter', `hue-rotate(${hue * 0.1}deg) brightness(1.1)`);
        }).on('mouseleave', function () {
            $(this).css('filter', 'none');
        });
    });

    // Interactive card color effects
    $('.card, .product-card, .category-card').on('mouseenter', function () {
        $(this).css({
            'box-shadow': '0 10px 30px rgba(102, 126, 234, 0.4)',
            'border-color': 'rgba(102, 126, 234, 0.5)'
        });
    }).on('mouseleave', function () {
        $(this).css({
            'box-shadow': '',
            'border-color': ''
        });
    });
}

// Add ripple effect to clickable elements
function addRippleEffects() {
    $('.btn, .product-card, .category-card, .badge').on('click', function (e) {
        const ripple = $('<span class="ripple"></span>');
        const size = Math.max($(this).width(), $(this).height());
        const x = e.pageX - $(this).offset().left - size / 2;
        const y = e.pageY - $(this).offset().top - size / 2;

        ripple.css({
            width: size + 'px',
            height: size + 'px',
            top: y + 'px',
            left: x + 'px',
            position: 'absolute',
            borderRadius: '50%',
            background: 'rgba(255, 255, 255, 0.6)',
            animation: 'ripple-animation 0.6s ease-out',
            pointerEvents: 'none'
        });

        $(this).css('position', 'relative').css('overflow', 'hidden');
        $(this).append(ripple);

        setTimeout(() => ripple.remove(), 600);
    });
}

// Add CSS for ripple animation
if (!$('#ripple-animation-style').length) {
    $('<style id="ripple-animation-style">').text(`
        @keyframes ripple-animation {
            0% {
                transform: scale(0);
                opacity: 1;
            }
            100% {
                transform: scale(4);
                opacity: 0;
            }
        }
    `).appendTo('head');
}

// Color transition on scroll
function colorTransitionOnScroll() {
    $(window).on('scroll', function () {
        const scrollPos = $(window).scrollTop();
        const windowHeight = $(window).height();

        // Change navbar color based on scroll
        if (scrollPos > 100) {
            $('.navbar').css({
                'background': 'linear-gradient(135deg, rgba(102, 126, 234, 0.95), rgba(118, 75, 162, 0.95))',
                'box-shadow': '0 4px 20px rgba(0, 0, 0, 0.2)'
            });
        } else {
            $('.navbar').css({
                'background': '',
                'box-shadow': ''
            });
        }

        // Animate elements with color
        $('.product-card, .category-card').each(function () {
            const elementTop = $(this).offset().top;
            const elementBottom = elementTop + $(this).outerHeight();

            if (elementTop < scrollPos + windowHeight && elementBottom > scrollPos) {
                $(this).addClass('fade-in-up');
            }
        });
    });
}

// Interactive color theme toggle
function addColorThemeInteraction() {
    // Add theme colors array
    const themes = [
        { primary: '#667eea', secondary: '#764ba2', name: 'Purple' },
        { primary: '#f093fb', secondary: '#f5576c', name: 'Pink' },
        { primary: '#4facfe', secondary: '#00f2fe', name: 'Blue' },
        { primary: '#43e97b', secondary: '#38f9d7', name: 'Green' }
    ];

    // Cycle through themes on special key combination (Ctrl+Shift+T)
    let currentTheme = 0;
    $(document).on('keydown', function (e) {
        if (e.ctrlKey && e.shiftKey && e.key === 'T') {
            currentTheme = (currentTheme + 1) % themes.length;
            const theme = themes[currentTheme];

            $(':root').css({
                '--primary-color': theme.primary,
                '--secondary-color': theme.secondary
            });

            showToast(`Theme changed to ${theme.name}!`, 'info');
        }
    });
}

// Interactive price animation
function animatePrices() {
    $('.price').each(function () {
        $(this).on('mouseenter', function () {
            $(this).css({
                'transform': 'scale(1.15) rotate(-5deg)',
                'text-shadow': '0 0 20px rgba(102, 126, 234, 0.8)'
            });
        }).on('mouseleave', function () {
            $(this).css({
                'transform': '',
                'text-shadow': ''
            });
        });
    });
}

// Scroll to top with color animation
function createScrollToTopButton() {
    if ($('.scroll-to-top').length === 0) {
        const scrollBtn = $('<div class="scroll-to-top"><i class="fas fa-arrow-up"></i></div>');
        $('body').append(scrollBtn);

        $(window).on('scroll', function () {
            if ($(this).scrollTop() > 300) {
                scrollBtn.addClass('show');
            } else {
                scrollBtn.removeClass('show');
            }
        });

        scrollBtn.on('click', function () {
            $('html, body').animate({ scrollTop: 0 }, 600);
            $(this).css({
                'transform': 'rotate(360deg) scale(1.3)',
                'background': 'linear-gradient(135deg, #43e97b, #38f9d7)'
            });
            setTimeout(() => {
                $(this).css({
                    'transform': '',
                    'background': ''
                });
            }, 600);
        });
    }
}

// Interactive notification dot
function addNotificationPulse() {
    $('.notification-dot, #cart-count').each(function () {
        if (parseInt($(this).text()) > 0) {
            $(this).css({
                'animation': 'pulse 2s ease-in-out infinite',
                'box-shadow': '0 0 15px rgba(239, 68, 68, 0.7)'
            });
        }
    });
}

// Color highlight on form focus
function enhanceFormInteractions() {
    $('input, textarea, select').on('focus', function () {
        $(this).parent().css({
            'background': 'linear-gradient(135deg, rgba(102, 126, 234, 0.05), rgba(118, 75, 162, 0.05))',
            'border-radius': '8px',
            'padding': '10px',
            'transition': 'all 0.3s ease'
        });
    }).on('blur', function () {
        $(this).parent().css({
            'background': '',
            'padding': ''
        });
    });
}

// Interactive badge effects
function enhanceBadgeInteractions() {
    $('.badge').on('mouseenter', function () {
        const originalBg = $(this).css('background');
        $(this).data('originalBg', originalBg);
        $(this).css({
            'transform': 'scale(1.15) rotate(5deg)',
            'filter': 'brightness(1.2)',
            'box-shadow': '0 6px 20px rgba(0, 0, 0, 0.3)'
        });
    }).on('mouseleave', function () {
        $(this).css({
            'transform': '',
            'filter': '',
            'box-shadow': ''
        });
    });
}

// Add color glow to images on hover
function addImageGlowEffect() {
    $('img').on('mouseenter', function () {
        $(this).css({
            'box-shadow': '0 0 30px rgba(102, 126, 234, 0.6)',
            'filter': 'brightness(1.1)',
            'border-radius': '8px'
        });
    }).on('mouseleave', function () {
        $(this).css({
            'box-shadow': '',
            'filter': '',
            'border-radius': ''
        });
    });
}

// Initialize all interactive color effects
$(document).ready(function () {
    setTimeout(function () {
        addDynamicColorEffects();
        addRippleEffects();
        colorTransitionOnScroll();
        addColorThemeInteraction();
        animatePrices();
        createScrollToTopButton();
        addNotificationPulse();
        enhanceFormInteractions();
        enhanceBadgeInteractions();
        addImageGlowEffect();
    }, 500);
});

// Refresh color effects when new content is loaded
$(document).ajaxComplete(function () {
    addDynamicColorEffects();
    addRippleEffects();
    animatePrices();
    addNotificationPulse();
    enhanceBadgeInteractions();
});