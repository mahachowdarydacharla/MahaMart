self.addEventListener("install", event => {
    event.waitUntil(self.skipWaiting());
});

self.addEventListener("activate", event => {
    event.waitUntil(self.clients.claim());
});

self.addEventListener("fetch", event => {
    if (event.request.method === "GET" &&
        event.request.mode === "navigate") {
        event.respondWith(
            fetch(event.request).catch(() =>
                new Response(
                    "MahaMart: Please connect to the internet.",
                    {
                        status: 503,
                        headers: {
                            "Content-Type": "text/plain"
                        }
                    }
                )
            )
        );
    }
});
