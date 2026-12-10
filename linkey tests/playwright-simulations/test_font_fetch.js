const https = require('https');
const url = 'https://fonts.googleapis.com/css2?family=ADLaM+Display&family=Audiowide&family=Cherry+Swash:wght@400;700&family=Croissant+One&family=MuseoModerno:wght@400;600;700&family=Pixelify+Sans:wght@400;600;700&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Poppins:wght@400;500;600;700&family=Solway:wght@400;500;700&family=UnifrakturMaguntia&display=swap';

https.get(url, { headers: { 'User-Agent': 'Mozilla/5.0' } }, res => {
  console.log('Status:', res.statusCode);
  let data = '';
  res.on('data', chunk => data += chunk);
  res.on('end', () => {
    console.log('Length:', data.length);
    console.log('Has ADLaM Display:', data.includes('ADLaM Display'));
    console.log('Has Audiowide:', data.includes('Audiowide'));
    console.log('Has Solway:', data.includes('Solway'));
    console.log('Has Pixelify Sans:', data.includes('Pixelify Sans'));
    console.log('Has UnifrakturMaguntia:', data.includes('UnifrakturMaguntia'));
  });
}).on('error', e => console.error(e));
