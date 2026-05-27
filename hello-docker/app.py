

// filepath: c:\Users\amegd\OneDrive\Desktop\Project\Docker practise\hello-docker\public\index.html
<!doctype html>
<html>
  <head>
    <meta charset="utf-8" />
    <title>Hello Docker</title>
    <style>body{font-family:Arial;margin:40px}</style>
  </head>
  <body>
    <h1>Hello from Docker!</h1>
    <p id="host">Loading hostname...</p>
    <script>
      fetch('/api/hostname').then(r=>r.json()).then(j=>document.getElementById('host').textContent = 'Hostname: ' + j.hostname).catch(()=>{});
    </script>
  </body>
</html>