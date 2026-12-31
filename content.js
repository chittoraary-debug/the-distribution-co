// Edit this file to update the site.
window.SITE = {
  email: "founder@earlycustomers.com",
  booking: "", // your Calendly or Cal.com link. While empty, Book a call opens an email.
  // To add a film: put name.mp4 (full film), name-loop.mp4 (short silent clip)
  // and name.jpg (cover) in the films folder, then add a line here.
  launch: [
    { name: "Early Customers", about: "Launch film", file: "earlycustomers" },
    { name: "Skai.trade", about: "Launch film", file: "skai" },
    { name: "Create",     about: "Launch film", file: "create" },
    { name: "Skedul",     about: "Launch film", file: "skedul" },
    { name: "Carpool",    about: "Launch film", file: "carpool" },
    { name: "Flowly",     about: "Launch film", file: "flowly" }
  ],
  short: [
    { name: "Star Wars",  about: "Explainer", file: "starwars" },
    { name: "Muji",       about: "Explainer", file: "muji" }
  ],
  // A film can also play from YouTube: add youtube: "the id after v= in its link" to its line.
  long: [
    { name: "Creator edit", about: "YouTube", file: "yt-creator" },
    { name: "Finance edit", about: "YouTube", file: "yt-finance" }
  ]
};
