# Run after copying a new Incisor build in: re-adds the home-screen app tags.
p='index.html'; s=open(p).read()
if 'manifest.webmanifest' not in s:
    s=s.replace('user-scalable=no">','user-scalable=no,viewport-fit=cover">\n        <meta name="apple-mobile-web-app-capable" content="yes">\n        <meta name="theme-color" content="#000000">\n        <link rel="manifest" href="manifest.webmanifest">',1)
    s=s.replace('content="Project Name\u2122"','content="Grand Line"')
    open(p,'w').write(s)
