<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Hacktoberfest 2025 Contributors</title>

  <!-- Fonts & Icons -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet" />
  <link href="https://cdn.jsdelivr.net/npm/remixicon@4.5.0/fonts/remixicon.css" rel="stylesheet" />

  <!-- Styles -->
  <link rel="stylesheet" href="css/style.css" />
</head>

<body>
  <div class="container">
    <!-- Navigation -->
    <nav class="navbar-glass">
      <h2 class="logo">Contributor Showcase</h2>
      <a href="https://github.com/withaarzoo/Hacktoberfest2025" target="_blank" class="nav-link">
        <i class="ri-github-fill"></i> GitHub Repo
      </a>
    </nav>

    <!-- Hero Section -->
    <header class="hero">
      <div class="hero-content">
        <h1>Meet Our Amazing Community 🌟</h1>
        <p class="subtitle">
          A heartfelt thank-you to all the developers who have contributed their time and
          expertise to this project. Together, we make open source stronger!
        </p>
        <a href="https://github.com/withaarzoo/Hacktoberfest2025" target="_blank" class="cta-button">
          View on GitHub
        </a>
      </div>
    </header>

    <!-- Contributors Section -->
    <main>
      <h2 class="section-title">Our Contributors</h2>

      <div class="search-container">
        <form id="search-form" class="search-bar">
          <i class="ri-search-line search-icon"></i>
          <input type="text" id="search-input" placeholder="Search by username..." />
          <button type="submit" class="search-button">
            <i class="ri-arrow-right-line"></i>
          </button>
        </form>
      </div>

      <div id="loader"></div>
      <div id="contributors-container"></div>

      <div id="load-more-container">
        <button id="load-more-button" class="cta-button">Load More</button>
      </div>
    </main>

    <!-- Footer -->
    <footer>
      <p>&copy; 2025 Contributor Showcase. Built with ❤️ for Hacktoberfest 2025.</p>
    </footer>
  </div>

  <!-- JavaScript -->
  <script src="js/main.js"></script>

  <!-- Contribution Section -->
  <section id="how-to-contribute" style="padding: 2rem; font-family: 'Poppins', sans-serif; line-height: 1.6;">
    <h2>🎉 Hacktoberfest 2025 – How to Contribute</h2>
    <p>
      Contributing to this project is a simple, three-step process. Follow these instructions carefully to get your
      pull request merged and count toward your Hacktoberfest goals!
    </p>

    <h3>⏳ Step 1: Create Your Component Locally</h3>
    <ol>
      <li><strong>Fork the Repository:</strong> Click the “Fork” button at the top right to create your own copy.</li>
      <li>
        <strong>Clone Your Fork:</strong>
        <pre><code>git clone https://github.com/YOUR_USERNAME/Hacktoberfest2025.git
cd Hacktoberfest2025</code></pre>
      </li>
      <li>
        <strong>Choose a Component and Create Your Folder:</strong><br />
        Navigate to the <code>projects</code> directory. Choose a category (e.g., buttons, loaders, checkboxes).
        Inside it, create a new folder named with your GitHub username:
        <pre><code>projects/buttons/your_username</code></pre>
      </li>
      <li>
        <strong>Set Up the File Structure:</strong><br />
        <pre><code>your_username/
├── assets/
│   └── images/
├── css/
│   └── style.css
├── js/
│   └── main.js
└── index.html</code></pre>
      </li>
      <li><strong>Build Your Component:</strong> Code your unique UI component within your <code>index.html</code>.</li>
    </ol>

    <h3>🚀 Step 2: Deploy Your Component to Netlify</h3>
    <ol>
      <li>Log in to <a href="https://www.netlify.com" target="_blank">Netlify</a>.</li>
      <li>Select <strong>“Add new site” → “Deploy manually”</strong>.</li>
      <li>
        Drag and drop <code>your_username</code> folder (not the whole project) into the upload area.
      </li>
      <li>
        Rename your site and copy its live URL, e.g.:
        <code>https://your-project-name.netlify.app</code>
      </li>
    </ol>

    <h3>🧩 Step 3: Add Your Details & Create a Pull Request</h3>
    <ol>
      <li>
        Open the <code>contributors.json</code> file in the root of the project.
        Add your details at the <strong>end of the list</strong> like this:
        <pre><code>{
  "name": "Your Name",
  "occupation": "Your Occupation (e.g., Web Developer)",
  "place": "Your City, Country",
  "bio": "A short, fun bio about yourself!",
  "github_profile_url": "https://github.com/your_username",
  "project_netlify_link": "https://your-project-name.netlify.app"
}</code></pre>
      </li>
      <li>
        Commit & push your changes:
        <pre><code>git add .
git commit -m "feat: Add [Your Component Name] by [Your Username]"
git push origin main</code></pre>
      </li>
      <li>
        Go to your forked repo on GitHub → Click “Contribute” → “Open pull request” → Add a clear title and description.
      </li>
    </ol>

    <h3>⚙️ Contribution Guidelines & Rules</h3>
    <ul>
      <li>✅ Original Work: Your component must be your own creation.</li>
      <li>📱 Responsive Design: Ensure it looks great on all devices.</li>
      <li>📁 Follow Structure: Stick to the provided folder format.</li>
      <li>💡 One Component Per PR: Submit one component per pull request.</li>
      <li>✨ Be Kind: Encourage and support fellow contributors.</li>
    </ul>

    <p>
      💖 Remember: Always make <strong>more than 6 pull requests</strong> — one might not count if a project gets excluded.
      So stay safe, creative, and enjoy contributing! 🌈
    </p>
  </section>
</body>
</html>
