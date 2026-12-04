const full = require("./deck_spec.js");
module.exports = Object.assign({}, full, { slides: full.slides.filter((s) => s.title.startsWith("Four measurements on this chip")) });
