// client.js
const servers = {
  python: "http://127.0.0.1:8000",
  js: "http://127.0.0.1:3000"
};

for (const [name, baseUrl] of Object.entries(servers)) {
  console.log(`\n--- Talking to ${name} server ---`);

  // GET
  const getRes = await fetch(`${baseUrl}/data`);
  const getData = await getRes.json();
  console.log("GET response:", getData);

  // POST
  const payload = { from: "js-client", to: name };
  const postRes = await fetch(`${baseUrl}/data`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  const postData = await postRes.json();
  console.log("POST response:", postData);
}
