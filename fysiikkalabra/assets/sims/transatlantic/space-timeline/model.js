// Timeline data (Transatlantic Space Camp, lesson 1; work queue 75.G, B 383). Loaded before sim.js as window.TimelineData.
// 25 events, 1957 to 2026, oldest first. Every date and fact was read on the NASA or ESA page named in `src`
// (title + url) and checked on 12 December 2026; an event with no such page is not on the timeline.
// t = the date as a decimal year (for the scale bar and the clock); d = the date as shown; th = themes.
// The photos are the three NASA photos of the first version (credit lines below); every other picture is a drawing
// made for this course (img/p-*.svg and the three earlier drawings), and its credit line says so.
(function () {
  const NASA = 'NASA content is generally not subject to copyright in the United States; NASA is acknowledged as the source. ';
  const DRAW = 'Drawing made for this course, not a photo. ';
  const N = (title, url) => ({ who: 'NASA', title, url });
  const ISS_PHOTO = 'Photo: NASA, taken from Space Shuttle Endeavour (STS-134), 29 May 2011. Source: nasa.gov, “International Space Station” (image article). Resized and cropped. ' + NASA;
  const ISS_ALT = 'The International Space Station seen from above: a long horizontal truss with large brown solar panel wings on both sides, over white clouds and dark land.';
  const A = {
    sat: 'A drawing of a small round satellite with four long antennas above the curved edge of Earth.',
    cap: 'A drawing of a cone-shaped crew capsule in space, with the Moon as a grey disc behind it.',
    shu: 'A drawing of a winged space plane on a tall tank with two thin boosters, rising from the ground.',
    prb: 'A drawing of a space probe with a large round dish antenna and a long boom.',
    rov: 'A drawing of a six-wheeled rover with a mast and a camera on pale orange ground.',
    lan: 'A drawing of a small lander standing on grey ground, with a parachute above it.',
    a11: 'A drawing of a lander standing on the grey Moon, with Earth in the black sky.',
    a17: 'A drawing of a small two-seat rover on the grey Moon beside tracks in the dust.',
    hub: 'A drawing of a telescope with two solar panels in orbit above the curved edge of Earth.',
  };
  const D = (img, alt) => ({ img, w: 320, h: 180, alt });
  const EVENTS = [
    { id: 'sputnik', t: 1957.76, y: 1957, d: '4 October 1957', n: 'Sputnik 1', s: 'First satellite in orbit', th: ['orbit'], ...D('p-satellite.svg', A.sat),
      x: 'The Soviet Union launched Sputnik 1 on 4 October 1957. It was the first artificial satellite. It carried a radio transmitter, and people on Earth could receive its signal.',
      c: DRAW, src: N('65 Years Ago: Sputnik Ushers in the Space Age', 'https://www.nasa.gov/history/65-years-ago-sputnik-ushers-in-the-space-age/') },
    { id: 'vostok1', t: 1961.28, y: 1961, d: '12 April 1961', n: 'Vostok 1', s: 'First person in space', th: ['people', 'orbit'], ...D('p-capsule.svg', A.cap),
      x: 'On 12 April 1961, a Soviet cosmonaut flew around Earth in the spacecraft Vostok 1. He was the first person to orbit Earth. The flight lasted about 108 minutes.',
      c: DRAW, src: N('Yuri Gagarin: First Human in Space', 'https://science.nasa.gov/resource/yuri-gagarin-first-human-in-space/') },
    { id: 'apollo8', t: 1968.97, y: 1968, d: '21 to 27 December 1968', n: 'Apollo 8', s: 'First people to orbit the Moon', th: ['people', 'moon'], ...D('p-capsule.svg', A.cap),
      x: 'Apollo 8 was launched on 21 December 1968 and came back on 27 December. Its crew were the first people to orbit the Moon. They did not land.',
      c: DRAW, src: N('Apollo 8', 'https://www.nasa.gov/mission/apollo-8/') },
    { id: 'apollo11', t: 1969.55, y: 1969, d: '20 July 1969', n: 'Apollo 11', s: 'First people land on the Moon', th: ['people', 'moon'], ...D('apollo-11.svg', A.a11),
      x: 'Apollo 11 landed on the Moon on 20 July 1969. Three people flew to the Moon, and two of them walked on it. It was the first crewed landing on the Moon.',
      c: DRAW, src: N('Apollo 11 Mission Overview', 'https://www.nasa.gov/history/apollo-11-mission-overview/') },
    { id: 'apollo13', t: 1970.28, y: 1970, d: '11 to 17 April 1970', n: 'Apollo 13', s: 'A mission that did not land', th: ['people', 'moon'], ...D('p-capsule.svg', A.cap),
      x: 'Apollo 13 was launched on 11 April 1970 and the crew returned to Earth on 17 April. It did not land on the Moon. Lesson 10 is about what went wrong and how the team solved it.',
      c: DRAW, src: N('Apollo 13', 'https://www.nasa.gov/mission/apollo-13/') },
    { id: 'apollo17', t: 1972.93, y: 1972, d: 'December 1972', n: 'Apollo 17', s: 'Last Apollo mission to land', th: ['people', 'moon'], ...D('apollo-17.svg', A.a17),
      x: 'Apollo 17, in December 1972, was the last Apollo mission to land. Seven Apollo missions set out to land on the Moon between 1969 and 1972, and six landed. Apollo 13 did not.',
      c: DRAW, src: N('Apollo 17', 'https://www.nasa.gov/mission/apollo-17/') },
    { id: 'voyager-launch', t: 1977.68, y: 1977, d: '5 September 1977', n: 'Voyager 1', s: 'A probe leaves for the outer planets', th: ['deep'], ...D('p-probe.svg', A.prb),
      x: 'Voyager 1 was launched on 5 September 1977. It is a robot probe: no one is on board. Its radio still sends data to Earth.',
      c: DRAW, src: N('Voyager 1: The Farthest Spacecraft', 'https://science.nasa.gov/mission/voyager/voyager-1/') },
    { id: 'sts1', t: 1981.28, y: 1981, d: '12 April 1981', n: 'STS-1', s: 'First flight of the Space Shuttle', th: ['people', 'orbit'], ...D('p-shuttle.svg', A.shu),
      x: 'The first Space Shuttle flight, STS-1, was launched on 12 April 1981. The shuttle orbiter came back to Earth and could fly again.',
      c: DRAW, src: N('STS-1', 'https://www.nasa.gov/mission/sts-1/') },
    { id: 'hubble', t: 1990.31, y: 1990, d: '24 April 1990', n: 'Hubble', s: 'Space telescope is launched', th: ['orbit'], ...D('hubble.svg', A.hub),
      x: 'Hubble was launched on 24 April 1990. It is a telescope with instruments that orbits Earth above the air.',
      c: DRAW, src: N('Hubble Space Telescope', 'https://science.nasa.gov/mission/hubble/') },
    { id: 'pathfinder', t: 1997.51, y: 1997, d: '4 July 1997', n: 'Mars Pathfinder', s: 'A landing on Mars', th: ['deep'], ...D('p-lander.svg', A.lan),
      x: 'The spacecraft Mars Pathfinder landed on Mars on 4 July 1997.',
      c: DRAW, src: N('Mars Pathfinder', 'https://science.nasa.gov/mission/mars-pathfinder/') },
    { id: 'iss-first', t: 1998.88, y: 1998, d: 'November 1998', n: 'Space station', s: 'First piece is launched', th: ['orbit'], img: 'iss.webp', w: 640, h: 246, alt: ISS_ALT,
      x: 'The first piece of the International Space Station was launched in November 1998. More pieces followed. The photo shows the station in 2011, when many of them had been joined.',
      c: ISS_PHOTO, src: N('International Space Station', 'https://www.nasa.gov/international-space-station/') },
    { id: 'iss-crew', t: 2000.84, y: 2000, d: 'November 2000', n: 'Space station', s: 'People live there without a break', th: ['people', 'orbit'], img: 'iss.webp', w: 640, h: 246, alt: ISS_ALT,
      x: 'Since November 2000, people have lived on the space station without a break. Today there are usually seven people on board, from several countries.',
      c: ISS_PHOTO, src: N('International Space Station Facts and Figures', 'https://www.nasa.gov/international-space-station/space-station-facts-and-figures/') },
    { id: 'mer', t: 2004.07, y: 2004, d: '3 and 24 January 2004', n: 'Spirit and Opportunity', s: 'Two rovers land on Mars', th: ['deep'], ...D('p-rover.svg', A.rov),
      x: 'The rovers Spirit and Opportunity landed on Mars in January 2004. NASA gives the dates 3 January and 24 January. They were robots that drove on another planet.',
      c: DRAW, src: N('Mars Exploration Rovers: Spirit and Opportunity', 'https://science.nasa.gov/mission/mars-exploration-rovers-spirit-and-opportunity/') },
    { id: 'huygens', t: 2005.04, y: 2005, d: '14 January 2005', n: 'Huygens', s: 'A landing on Titan', th: ['deep'], ...D('p-lander.svg', A.lan),
      x: 'The European probe Huygens landed on Titan, a moon of Saturn, on 14 January 2005. It was the first landing on a body in the outer Solar System.',
      c: DRAW, src: { who: 'NASA', title: 'Huygens Probe', url: 'https://science.nasa.gov/mission/cassini/spacecraft/huygens-probe/' } },
    { id: 'curiosity', t: 2012.6, y: 2012, d: '6 August 2012', n: 'Curiosity', s: 'A rover lands on Mars', th: ['deep'], ...D('p-rover.svg', A.rov),
      x: 'The rover Curiosity landed on Mars on 6 August 2012. It is still a robot scientist: it drives, takes pictures and studies rocks.',
      c: DRAW, src: N('Mars Science Laboratory: Curiosity Rover', 'https://science.nasa.gov/mission/msl-curiosity/') },
    { id: 'voyager-iss', t: 2012.65, y: 2012, d: 'August 2012', n: 'Voyager 1', s: 'Enters interstellar space', th: ['deep'], ...D('p-probe.svg', A.prb),
      x: 'NASA dates the moment Voyager 1 entered interstellar space to August 2012. It was the first spacecraft to get there.',
      c: DRAW, src: N('Voyager 1: The Farthest Spacecraft', 'https://science.nasa.gov/mission/voyager/voyager-1/') },
    { id: 'philae', t: 2014.87, y: 2014, d: '12 November 2014', n: 'Rosetta and Philae', s: 'First landing on a comet', th: ['deep'], ...D('p-lander.svg', A.lan),
      x: 'The European lander Philae touched down on comet 67P on 12 November 2014. It had travelled there on the Rosetta spacecraft. It was the first landing on a comet.',
      c: DRAW, src: { who: 'ESA', title: 'Touchdown! Rosetta’s Philae probe lands on comet', url: 'https://www.esa.int/Newsroom/Press_Releases/Touchdown!_Rosetta_s_Philae_probe_lands_on_comet' } },
    { id: 'newhorizons', t: 2015.54, y: 2015, d: '14 July 2015', n: 'New Horizons', s: 'A fly-by of Pluto', th: ['deep'], ...D('p-probe.svg', A.prb),
      x: 'The probe New Horizons flew past the dwarf planet Pluto and its moons on 14 July 2015.',
      c: DRAW, src: N('New Horizons', 'https://science.nasa.gov/mission/new-horizons/') },
    { id: 'demo2', t: 2020.41, y: 2020, d: '30 May 2020', n: 'Crew Dragon Demo-2', s: 'A company launches astronauts', th: ['people', 'orbit', 'company'], ...D('p-capsule.svg', A.cap),
      x: 'On 30 May 2020, a Falcon 9 rocket and a Crew Dragon spacecraft, both from the company SpaceX, launched two NASA astronauts from Florida to the space station. It was a test flight, and the first launch of astronauts from US soil since the Space Shuttle ended in 2011.',
      c: DRAW, src: N('NASA Astronauts Launch from America in Historic Test Flight of SpaceX Crew Dragon', 'https://www.nasa.gov/news-release/nasa-astronauts-launch-from-america-in-historic-test-flight-of-spacex-crew-dragon/') },
    { id: 'perseverance', t: 2021.13, y: 2021, d: '18 February 2021', n: 'Perseverance', s: 'A new rover lands on Mars', th: ['deep'], ...D('p-rover.svg', A.rov),
      x: 'The rover Perseverance landed on Mars on 18 February 2021. It carried the helicopter Ingenuity.',
      c: DRAW, src: N('Mars 2020: Perseverance Rover', 'https://science.nasa.gov/mission/mars-2020-perseverance/') },
    { id: 'ingenuity', t: 2021.3, y: 2021, d: '19 April 2021', n: 'Ingenuity', s: 'First powered flight on Mars', th: ['deep'], img: 'perseverance.webp', w: 560, h: 476,
      alt: 'A six-wheeled Mars rover standing on pale, rocky orange ground under a hazy salmon-coloured sky.',
      x: 'On 19 April 2021, the robot helicopter Ingenuity made the first powered flight on another planet. The photo does not show Ingenuity. It shows Perseverance, a rover that works on Mars today.',
      c: 'Photo: NASA/JPL-Caltech/MSSS. Perseverance self-portrait at “Lac de Charmes”, 11 March 2026. Source: nasa.gov, “Perseverance Stuns in New Selfie”. Resized. ' + NASA,
      src: N('Ingenuity Mars Helicopter', 'https://science.nasa.gov/mission/mars-2020-perseverance/ingenuity-mars-helicopter/') },
    { id: 'webb', t: 2021.98, y: 2021, d: '25 December 2021', n: 'James Webb Space Telescope', s: 'A new space telescope is launched', th: ['deep'], ...D('hubble.svg', A.hub),
      x: 'The James Webb Space Telescope was launched on 25 December 2021. NASA released its first science images in July 2022.',
      c: DRAW + 'The drawing shows Hubble, a telescope in orbit around Earth, not Webb.', src: N('James Webb Space Telescope', 'https://science.nasa.gov/mission/webb/') },
    { id: 'artemis1', t: 2022.87, y: 2022, d: '16 November to 11 December 2022', n: 'Artemis I', s: 'Uncrewed test flight to the Moon', th: ['moon'], img: 'artemis-launch.webp', w: 640, h: 450,
      alt: 'At night, a tall orange and white rocket lifts off between lightning towers, with bright flame and smoke clouds under it.',
      x: 'Artemis I was a test flight with no people on board. It was launched on 16 November 2022 and flew until 11 December 2022. The rocket and its Orion spacecraft lifted off from Launch Complex 39B in Florida.',
      c: 'Photo: NASA/Bill Ingalls, 16 November 2022. Source: nasa.gov, “Artemis I”. Cropped and resized. ' + NASA, src: N('Artemis I', 'https://www.nasa.gov/mission/artemis-i/') },
    { id: 'artemis2', t: 2026.25, y: 2026, d: '1 to 10 April 2026', n: 'Artemis II', s: 'People fly around the Moon again', th: ['people', 'moon'], ...D('p-capsule.svg', A.cap),
      x: 'Artemis II was launched on 1 April 2026 and ended on 10 April 2026. NASA calls it a crewed flight past the Moon, with four people on board.',
      c: DRAW, src: N('Artemis II: NASA’s First Crewed Lunar Flyby in 50 Years', 'https://www.nasa.gov/mission/artemis-ii/') },
    { id: 'lightday', t: 2026.88, y: 2026, d: '18 November 2026', n: 'Voyager 1', s: 'One light-day from Earth', th: ['deep'], ...D('p-probe.svg', A.prb),
      x: 'On 18 November 2026, Voyager 1 reached a distance of one light-day from Earth, about 25.9 billion kilometres. A radio signal needs about one day to reach it.',
      c: DRAW, src: N('NASA’s Voyager 1 Makes History Reaching One Light-Day From Earth', 'https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/') },
  ];
  const THEMES = [['people', 'People'], ['moon', 'The Moon'], ['deep', 'Mars and deep space'], ['orbit', 'Earth orbit'], ['company', 'Companies']];
  const ERAS = [[1976, 'Racing to the Moon'], [2012, 'Shuttles, stations and probes'], [9999, 'Robots, companies and the Moon again']];
  window.TimelineData = { EVENTS, THEMES, ERAS, CHECKED: '12 December 2026' };
})();
