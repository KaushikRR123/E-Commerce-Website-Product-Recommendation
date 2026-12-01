
/* =====================================
   API CONFIGURATION
===================================== */

const API_URL = "/api/products";


/* =====================================
   PRODUCT IMAGE DATABASE
===================================== */

function getCategoryImage(category) {

    const images = {

        Laptop:
            "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600",

        Mobile:
            "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600",

        Headphones:
            "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600",

        Shoes:
            "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",

        Watch:
            "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600"

    };

    return images[category] ||
        "https://placehold.co/600x400?text=Product";
}


/* =====================================
   HELPER FUNCTIONS
===================================== */

// Format price
function formatPrice(price) {

    return "₹" + Number(price).toLocaleString("en-IN");

}


// Escape HTML
function escapeHTML(value) {

    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);

}


/* =====================================
   CART FUNCTIONALITY
===================================== */

function getCart() {

    try {

        return JSON.parse(
            localStorage.getItem("shopsmart_cart") || "[]"
        );

    } catch {

        return [];

    }

}


// Update cart count
function updateCartCount() {

    const cart = getCart();

    const count = cart.reduce(
        (total, item) => total + item.quantity,
        0
    );

    const element = document.getElementById("cart-count");

    if (element) {

        element.textContent = count;

    }

}


// Add product to cart
function addToCart(productId) {

    const cart = getCart();

    const existing = cart.find(
        item => Number(item.product_id) === productId
    );

    if (existing) {

        existing.quantity += 1;

    } else {

        cart.push({

            product_id: productId,
            quantity: 1

        });

    }

    localStorage.setItem(
        "shopsmart_cart",
        JSON.stringify(cart)
    );

    updateCartCount();

    alert("Product added to cart!");

}


/* =====================================
   PRODUCT CARD DESIGN
===================================== */

function createProductCard(product, recommendation = false) {

    const scoreHTML = recommendation
        ? `
            <span class="score">
                Match Score: ${escapeHTML(product.final_score)}%
            </span>
        `
        : "";

    const image = getCategoryImage(product.category);

    return `

        <div class="product-card">

            <div class="product-image">

                <img
                    src="${image}"
                    alt="${escapeHTML(product.product_name)}"
                    loading="lazy"
                    onerror="this.onerror=null;this.src='https://placehold.co/600x400?text=Product'"
                >

            </div>


            <div class="product-info">

                <p class="category">
                    ${escapeHTML(product.category)}
                </p>

                <h3>
                    ${escapeHTML(product.product_name)}
                </h3>

                <p>
                    ${escapeHTML(product.brand)}
                </p>

                <p class="price">
                    ${formatPrice(product.price)}
                </p>

                ${scoreHTML}

                <div class="product-actions">

                    <a
                        href="/product/${product.product_id}"
                        class="btn primary-btn">
                        View Product
                    </a>

                    <button
                        class="btn secondary-btn add-cart"
                        data-id="${product.product_id}">
                        Add to Cart
                    </button>

                </div>

            </div>

        </div>

    `;

}


/* =====================================
   LOAD ALL PRODUCTS
===================================== */

async function loadProducts(search = "", category = "") {

    const container =
        document.getElementById("product-list");

    if (!container) return;

    container.innerHTML = "<p>Loading products...</p>";

    try {

        const params = new URLSearchParams();

        if (search) {

            params.set("search", search);

        }

        if (category) {

            params.set("category", category);

        }

        const response = await fetch(
            `${API_URL}?${params.toString()}`
        );

        if (!response.ok) {

            throw new Error("Unable to load products");

        }

        const data = await response.json();

        const count =
            document.getElementById("product-count");

        if (count) {

            count.textContent =
                `${data.length} products found`;

        }

        if (data.length === 0) {

            container.innerHTML = `
                <p class="empty-message">
                    No products found.
                </p>
            `;

            return;

        }

        container.innerHTML = data.map(
            product => createProductCard(product)
        ).join("");

    } catch (error) {

        console.error(error);

        container.innerHTML = `
            <p class="empty-message">
                Unable to load products. Please refresh.
            </p>
        `;

    }

}


/* =====================================
   LOAD PRODUCT DETAILS
===================================== */

async function loadProductDetails() {

    const productId = Number(
        document.body.dataset.productId
    );

    const detailContainer =
        document.getElementById("product-details");

    const recommendationContainer =
        document.getElementById("recommendation-list");

    try {

        // Get selected product
        const productResponse = await fetch(
            `${API_URL}/${productId}`
        );

        if (!productResponse.ok) {

            throw new Error("Product not found");

        }

        const product = await productResponse.json();

        // Display product details
        detailContainer.innerHTML = `

            <div class="product-detail-card">

                <div class="detail-image">

                    <img
                        src="${getCategoryImage(product.category)}"
                        alt="${escapeHTML(product.product_name)}"
                        onerror="this.onerror=null;this.src='https://placehold.co/600x400?text=Product'"
                    >

                </div>


                <div class="detail-info">

                    <p class="eyebrow">
                        ${escapeHTML(product.category)}
                    </p>

                    <h1>
                        ${escapeHTML(product.product_name)}
                    </h1>

                    <p>
                        Brand: ${escapeHTML(product.brand)}
                    </p>

                    <p class="detail-price">
                        ${formatPrice(product.price)}
                    </p>

                    <h3>Description</h3>

                    <p>
                        ${escapeHTML(product.description)}
                    </p>

                    <h3>Features</h3>

                    <p>
                        ${escapeHTML(product.features)}
                    </p>

                    <button
                        class="btn primary-btn add-cart"
                        data-id="${product.product_id}">
                        Add to Cart
                    </button>

                </div>

            </div>

        `;


        // Get recommended products
        const recommendationResponse = await fetch(
            `${API_URL}/${productId}/recommendations`
        );

        if (!recommendationResponse.ok) {

            throw new Error("Unable to load recommendations");

        }

        const recommendations =
            await recommendationResponse.json();

        if (recommendations.length === 0) {

            recommendationContainer.innerHTML = `
                <p class="empty-message">
                    No recommendations available.
                </p>
            `;

            return;

        }

        recommendationContainer.innerHTML =
            recommendations.map(product =>
                createProductCard(product, true)
            ).join("");

    } catch (error) {

        console.error(error);

        detailContainer.innerHTML = `
            <p class="empty-message">
                Unable to load product details.
            </p>
        `;

        recommendationContainer.innerHTML = `
            <p class="empty-message">
                Unable to load recommendations.
            </p>
        `;

    }

}


/* =====================================
   ADD TO CART EVENT
===================================== */

document.addEventListener("click", function(event) {

    const button = event.target.closest(".add-cart");

    if (!button) return;

    const productId = Number(button.dataset.id);

    if (Number.isInteger(productId) && productId > 0) {

        addToCart(productId);

    }

});


/* =====================================
   SEARCH FUNCTIONALITY
===================================== */

const searchInput =
    document.getElementById("search-input");

const categoryFilter =
    document.getElementById("category-filter");

let searchTimeout;

if (searchInput) {

    searchInput.addEventListener("input", function() {

        clearTimeout(searchTimeout);

        searchTimeout = setTimeout(() => {

            loadProducts(
                searchInput.value.trim(),
                categoryFilter.value
            );

        }, 300);

    });

}


/* =====================================
   CATEGORY FILTER
===================================== */

if (categoryFilter) {

    categoryFilter.addEventListener("change", function() {

        loadProducts(
            searchInput.value.trim(),
            categoryFilter.value
        );

    });

}


/* =====================================
   INITIALIZE WEBSITE
===================================== */

document.addEventListener("DOMContentLoaded", function() {

    updateCartCount();

    const page = document.body.dataset.page;

    if (page === "home") {

        loadProducts();

    }

    if (page === "product") {

        loadProductDetails();

    }

});
