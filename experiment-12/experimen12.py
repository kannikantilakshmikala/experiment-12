
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Lakshmi Kala | Portfolio</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', sans-serif;
            scroll-behavior: smooth;
        }

        body {
            background: #0f172a;
            color: white;
        }

        /* Navbar */
        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 22px 8%;
            background: #111c32;
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .logo {
            font-size: 27px;
            font-weight: bold;
            color: #38bdf8;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin-left: 22px;
            font-size: 15px;
            transition: 0.3s;
        }

        nav a:hover {
            color: #38bdf8;
        }

        /* Home Section */
        .home {
            min-height: 90vh;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 60px 10%;
            gap: 40px;
        }

        .home-content h3 {
            font-size: 25px;
            color: #38bdf8;
        }

        .home-content h1 {
            font-size: 55px;
            margin: 15px 0;
        }

        .home-content h2 {
            font-size: 27px;
            color: #cbd5e1;
        }

        .home-content p {
            color: #94a3b8;
            margin: 20px 0 30px;
            line-height: 1.8;
            max-width: 550px;
        }

        .btn {
            display: inline-block;
            background: #38bdf8;
            color: #0f172a;
            padding: 13px 28px;
            border-radius: 30px;
            text-decoration: none;
            font-weight: bold;
            transition: 0.3s;
        }

        .btn:hover {
            background: white;
            transform: translateY(-3px);
        }

        .profile {
            width: 280px;
            height: 280px;
            border-radius: 50%;
            border: 6px solid #38bdf8;
            background: #1e293b;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 100px;
            font-weight: bold;
            color: #38bdf8;
            box-shadow: 0 0 40px #38bdf855;
            flex-shrink: 0;
        }

        /* Common Sections */
        section {
            padding: 80px 10%;
        }

        .heading {
            text-align: center;
            font-size: 36px;
            margin-bottom: 45px;
        }

        .heading span {
            color: #38bdf8;
        }

        /* About Section */
        .about p {
            max-width: 850px;
            margin: auto;
            text-align: center;
            color: #cbd5e1;
            line-height: 2;
            font-size: 17px;
        }

        /* Skills Section */
        .skills-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 25px;
        }

        .skill-box {
            background: #1e293b;
            padding: 35px 25px;
            text-align: center;
            border-radius: 12px;
            border: 1px solid #334155;
            transition: 0.3s;
        }

        .skill-box:hover {
            transform: translateY(-8px);
            border-color: #38bdf8;
        }

        .skill-box h3 {
            color: #38bdf8;
            margin-bottom: 15px;
            font-size: 22px;
        }

        .skill-box p {
            color: #cbd5e1;
            line-height: 1.7;
        }

        .skill-icon {
            font-size: 40px;
            margin-bottom: 15px;
        }

        /* Projects Section */
        .projects-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
            gap: 25px;
        }

        .project-box {
            background: #1e293b;
            padding: 30px;
            border-radius: 12px;
            border-bottom: 3px solid #38bdf8;
            transition: 0.3s;
        }

        .project-box:hover {
            transform: translateY(-7px);
        }

        .project-box h3 {
            color: #38bdf8;
            margin-bottom: 15px;
        }

        .project-box p {
            color: #cbd5e1;
            line-height: 1.7;
        }

        /* Education Section */
        .education-box {
            max-width: 650px;
            margin: auto;
            padding: 30px;
            background: #1e293b;
            border-radius: 12px;
            border-left: 4px solid #38bdf8;
        }

        .education-box h3 {
            color: #38bdf8;
            margin-bottom: 15px;
        }

        .education-box p {
            color: #cbd5e1;
            line-height: 1.9;
        }

        /* Contact Section */
        .contact-content {
            text-align: center;
        }

        .contact-content p {
            color: #cbd5e1;
            margin: 15px 0;
        }

        .contact-content a {
            color: #38bdf8;
            text-decoration: none;
        }

        .contact-content .btn {
            color: #0f172a;
        }

        /* Footer */
        footer {
            text-align: center;
            padding: 25px;
            background: #111c32;
            color: #94a3b8;
            line-height: 1.8;
        }

        /* Responsive Design */
        @media(max-width: 768px) {

            header {
                flex-direction: column;
                gap: 18px;
            }

            nav {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 12px;
            }

            nav a {
                margin: 0;
                font-size: 13px;
            }

            .home {
                flex-direction: column-reverse;
                text-align: center;
                padding-top: 50px;
            }

            .home-content h1 {
                font-size: 38px;
            }

            .home-content h2 {
                font-size: 21px;
            }

            .profile {
                width: 210px;
                height: 210px;
                font-size: 75px;
            }

            .heading {
                font-size: 29px;
            }
        }
    </style>
</head>

<body>

    <!-- Navigation Bar -->
    <header>

        <div class="logo">Lakshmi Kala.</div>

        <nav>
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#skills">Skills</a>
            <a href="#projects">Projects</a>
            <a href="#education">Education</a>
            <a href="#contact">Contact</a>
        </nav>

    </header>

    <!-- Home Section -->
    <section class="home" id="home">

        <div class="home-content">

            <h3>Hello, I'm</h3>

            <h1>Lakshmi Kala</h1>

            <h2>Python Developer | Web Developer | GenAI Enthusiast</h2>

            <p>
                Welcome to my professional portfolio!
                I am passionate about Python programming,
                Web Development and Generative AI.
                I enjoy exploring new technologies,
                developing creative solutions and building
                innovative digital experiences.
            </p>

            <a href="#contact" class="btn">Contact Me</a>

        </div>

        <div class="profile">LK</div>

    </section>

    <!-- About Section -->
    <section class="about" id="about">

        <h2 class="heading">About <span>Me</span></h2>

        <p>
            Hello! I am Lakshmi Kala, an enthusiastic and
            dedicated individual passionate about technology
            and innovation. My areas of interest include
            Python programming, Web Development and
            Generative AI. I enjoy learning new technologies,
            solving problems and creating user-friendly
            digital applications. My goal is to continuously
            improve my technical skills and build a successful
            career in the technology field.
        </p>

    </section>

    <!-- Skills Section -->
    <section id="skills">

        <h2 class="heading">My <span>Skills</span></h2>

        <div class="skills-container">

            <div class="skill-box">

                <div class="skill-icon">🐍</div>

                <h3>Python</h3>

                <p>
                    Python Programming, Problem Solving
                    and Application Development.
                </p>

            </div>

            <div class="skill-box">

                <div class="skill-icon">💻</div>

                <h3>Web Development</h3>

                <p>
                    Creating responsive and attractive
                    websites using HTML, CSS and JavaScript.
                </p>

            </div>

            <div class="skill-box">

                <div class="skill-icon">🤖</div>

                <h3>Generative AI</h3>

                <p>
                    Exploring AI tools, Prompt Engineering
                    and AI-powered applications.
                </p>

            </div>

        </div>

    </section>

    <!-- Projects Section -->
    <section id="projects">

        <h2 class="heading">My <span>Projects</span></h2>

        <div class="projects-container">

            <div class="project-box">

                <h3>Personal Portfolio</h3>

                <p>
                    A responsive personal portfolio website
                    developed using HTML and CSS to showcase
                    my skills and achievements.
                </p>

            </div>

            <div class="project-box">

                <h3>Web Development Project</h3>

                <p>
                    A modern and attractive website
                    designed with a clean layout and
                    user-friendly interface.
                </p>

            </div>

            <div class="project-box">

                <h3>Python Project</h3>

                <p>
                    A Python-based application designed
                    to perform useful tasks and demonstrate
                    programming concepts.
                </p>

            </div>

            <div class="project-box">

                <h3>Generative AI Project</h3>

                <p>
                    An AI-powered project exploring
                    Generative AI tools and prompt
                    engineering techniques.
                </p>

            </div>

        </div>

    </section>

    <!-- Education Section -->
    <section id="education">

        <h2 class="heading">My <span>Education</span></h2>

        <div class="education-box">

            <h3>Educational Qualification</h3>

            <p>
                <strong>Name:</strong> Lakshmi Kala<br>
                <strong>Qualification:</strong> Add your qualification<br>
                <strong>College/School:</strong> Add your institution<br>
                <strong>Year:</strong> Add your passing year
            </p>

        </div>

    </section>

    <!-- Contact Section -->
    <section id="contact">

        <h2 class="heading">Contact <span>Me</span></h2>

        <div class="contact-content">

            <p>
                Email:
                <a href="mailto:lakshmi@gmail.com">
                    lakshmi@gmail.com
                </a>
            </p>

            <p>Phone: +91 XXXXXXXXXX</p>

            <p>Location: Andhra Pradesh, India</p>

            <br>

            <a href="mailto:lakshmi@gmail.com" class="btn">
                Send Me an Email
            </a>

        </div>

    </section>

    <!-- Footer -->
    <footer>

        <p>© 2026 Lakshmi Kala. All Rights Reserved.</p>

        <p>Designed with ❤️ by Lakshmi Kala</p>

    </footer>

</body>
</html>
