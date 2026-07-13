document.addEventListener("DOMContentLoaded", () => {
    const btnEncrypt = document.getElementById("btnEncrypt");
    const btnDecrypt = document.getElementById("btnDecrypt");
    const inputText = document.getElementById("inputText");
    const shiftKey = document.getElementById("shiftKey");
    const outputText = document.getElementById("outputText");

    const processCipher = async (mode) => {
        const text = inputText.value;
        const shift = parseInt(shiftKey.value);

        if (!text) {
            typeWriterEffect("ERROR: Empty payload detected. Please provide input.");
            return;
        }

        try {
            const response = await fetch('/api/cipher', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text, shift, mode })
            });

            const data = await response.json();
            
            if (data.status === 'success') {
                typeWriterEffect(`[SUCCESS] Output generated:\n\n${data.result}`);
            } else {
                typeWriterEffect(`[SYSTEM FAILURE] ${data.message}`);
            }
        } catch (error) {
            typeWriterEffect(`[NETWORK ERROR] Could not connect to internal server.`);
        }
    };

    btnEncrypt.addEventListener("click", () => processCipher("encrypt"));
    btnDecrypt.addEventListener("click", () => processCipher("decrypt"));

    // Typewriter effect for terminal realism
    function typeWriterEffect(text) {
        outputText.innerHTML = "";
        let i = 0;
        const speed = 15; // milliseconds per character

        function type() {
            if (i < text.length) {
                outputText.innerHTML += text.charAt(i);
                i++;
                setTimeout(type, speed);
            }
        }
        type();
    }
});