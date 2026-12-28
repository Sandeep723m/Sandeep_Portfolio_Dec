// Use the visitor's calendar, including when the page stays open over New Year.
customElements.define('current-year', class extends HTMLElement {
  connectedCallback() {
    this.updateYear();
  }

  updateYear() {
    const now = new Date();
    this.textContent = String(now.getFullYear());
    const midnight = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1);
    this.timer = setTimeout(() => this.updateYear(), midnight - now);
  }

  disconnectedCallback() {
    clearTimeout(this.timer);
  }
});
