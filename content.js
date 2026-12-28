// Edit this file to update the site.
window.SITE = {
  email: "founder@earlycustomers.com",
  // To add a film: put name.mp4 (full film), name-loop.mp4 (short silent clip)
  // and name.jpg (cover) in the films folder, then add a line here.
  launch: [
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
  // YouTube edits show as stills until they can play. To make one play, add youtube: "the id after v= in its link"
  // or put name.mp4 in the films folder and remove still: true.
  long: [
    { name: "Creator edit", about: "YouTube", file: "yt-creator", still: true },
    { name: "Finance edit", about: "YouTube", file: "yt-finance", still: true }
  ]
};
