/* ═══════════════════════════════════════════════════════════════
   CLIENT REVIEWS shown on the home page under "What clients say".

   To add one: copy a block below, paste it at the TOP of the list
   (newest first), fill it in, and keep the comma after the closing }.
     name     required
     company  optional, e.g. "CEO, Acme" (delete the line if none)
     photo    optional, a square headshot in /assets/people/
     logo     optional, the company logo in /assets/logos/
              (with no photo, the logo stands in for it)
     text     required. Use \" if the review itself contains quotes.
   Then run: python3 ops/blog/build.py  (copies the reviews into the
   home page's HTML so search engines can read them)

   { name: "Jane Smith",
     company: "CEO, Acme Industrial",
     text: "The ZKK market report gave us the sizing we needed." },
   ═══════════════════════════════════════════════════════════════ */
var REVIEWS = [

  { name: "Matheus Martins",
    logo: "/assets/logos/josnoeLogo.svg",
    company: "Operations Manager, JosNoe Medical",
    text: "We had a great experience working with ZKK Consulting on a market research project supporting our medical device portfolio expansion. Jad and Zolomon were professional, responsive, and receptive to our feedback throughout the engagement. Their research was well-structured, transparent, and actionable, providing valuable insights that we are already applying to our pricing strategy and supplier negotiations. I would highly recommend ZKK to companies looking for reliable market research." },

  { name: "Jaxson Leiskau",
    photo: "/assets/people/jaxson-leiskau.jpg",
    logo: "/assets/logos/leiskauLogo.png",
    company: "Founder, Leiskau Solutions",
    text: "Hiring ZKK was one of the best decisions we made. They took a messy, open-ended question and came back with a clear answer, and every number in it traced to a source we could check ourselves. They were fast, easy to reach, and honest about what the data did and did not support. The work felt like it came from a team that cared about our outcome, not just the deliverable. If you need research you can make a real decision on, start with ZKK." },

  { name: "Brendan Pierce",
    photo: "/assets/people/brendan-pierce.jpg",
    logo: "/assets/logos/beCapitalLogo.svg",
    company: "Co-Founder, B&E Capital",
    text: "ZKK is easily the best consulting firm I’ve personally worked with. Their research combines deep industry insights, well-sourced analysis, and personalized consultation. The quality and depth of their work truly set them apart, and they deliver on exactly what they promise." },

  { name: "Madi Heck",
    photo: "/assets/people/madi-heck.jpg",
    logo: "/assets/logos/sageSpectraLogo.png",
    company: "CEO, SageSpectra",
    text: "Zolomon was a hardworking and dependable member of the SageSpectra team who supported our market research, market sizing, financial analysis, and competitive analysis. He approached each project thoughtfully and delivered thorough, high-quality work." },

  { name: "DynamicKPIs",
    logo: "/assets/logos/dynamicKpisLogo.png",
    text: "We hired Jad and Zolomon to review and quality check data and KPI outputs for various upgrades being rolled out to our clientele. They were thorough and diligent in their analysis, and proactive in suggesting modifications to our output format and internal processes that improved the results of our latest analytics. We will use them again on our next update." },

];
