const handler = require('../api/u.js');

async function testUHandler() {
  const req = {
    query: { handle: 'vinaysuthar' }
  };
  let statusCode = 200;
  let headers = {};
  let body = '';

  const res = {
    status(c) {
      statusCode = c;
      return this;
    },
    setHeader(k, v) {
      headers[k] = v;
      return this;
    },
    send(b) {
      body = b;
      return this;
    }
  };

  await handler(req, res);

  console.log('Status:', statusCode);
  console.log('Content-Type:', headers['Content-Type']);
  console.log('Has og:title:', body.includes('property="og:title"'));
  console.log('Has og:image:', body.includes('property="og:image"'));
  console.log('Has twitter:card:', body.includes('name="twitter:card"'));
  console.log('Has Vinay Suthar in title:', body.includes('Vinay Suthar (@vinaysuthar)'));
  
  if (body.includes('property="og:image"')) {
    const match = body.match(/<meta property="og:image" content="([^"]+)"/);
    console.log('Injected og:image URL:', match ? match[1] : 'not found');
  }
}

testUHandler();
