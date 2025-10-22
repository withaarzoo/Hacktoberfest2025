const button = document.getElementById("quantum-btn");
const particlesWrapper = document.querySelector(".particles");

button.addEventListener("click", (e) => {
    const { top, left } = button.getBoundingClientRect();
    const clickX = e.clientX - left;
    const clickY = e.clientY - top;

    for (let i = 0; i < 20; i++) {
        const particle = document.createElement("div");
        particle.className = "particle";

        const angle = Math.random() * 2 * Math.PI;
        const radius = Math.random() * 80 + 20;

        const x = Math.cos(angle) * radius;
        const y = Math.sin(angle) * radius;

        particle.style.left = `${clickX}px`;
        particle.style.top = `${clickY}px`;
        particle.style.setProperty("--x", `${x}px`);
        particle.style.setProperty("--y", `${y}px`);

        particlesWrapper.appendChild(particle);

        // Remove after animation
        particle.addEventListener("animationend", () => {
            particle.remove();
        });
    }
});
