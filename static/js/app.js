document.addEventListener("DOMContentLoaded", () => {
    const imageInput = document.getElementById("image");
    const textInput = document.getElementById("text");
    const voiceType = document.getElementById("voice_type");
    const quality = document.getElementById("quality");
    const generateBtn = document.getElementById("generateBtn");
    const statusDiv = document.getElementById("status");
    const resultDiv = document.getElementById("result");

    function showStatus(message) {
        statusDiv.innerHTML = message;
    }

    function resetResult() {
        resultDiv.innerHTML = "";
    }

    function setLoading(isLoading) {
        generateBtn.disabled = isLoading;
        generateBtn.innerText = isLoading ? "Generating..." : "Generate";
    }

    function showVideo(videoUrl) {
        const freshUrl = `${videoUrl}?t=${Date.now()}`;

        resultDiv.innerHTML = `
            <div class="video-card">
                <h3>Generated Video</h3>
                <video id="outputVideo" controls autoplay playsinline preload="auto">
                    <source src="${freshUrl}" type="video/mp4">
                    Your browser does not support video.
                </video>
                <br><br>
                <a class="open-link" href="${freshUrl}" target="_blank">Open Video</a>
            </div>
        `;

        const video = document.getElementById("outputVideo");
        if (video) {
            video.load();
            video.play().catch(() => {});
        }

        resultDiv.scrollIntoView({ behavior: "smooth", block: "start" });
    }

    generateBtn.addEventListener("click", async () => {
        const imageFile = imageInput.files[0];
        const textValue = textInput.value.trim();

        if (!imageFile) {
            showStatus("Please choose an image.");
            return;
        }

        if (!textValue) {
            showStatus("Please enter text.");
            return;
        }

        showStatus("Processing... Please wait.");
        resetResult();
        setLoading(true);

        const formData = new FormData();
        formData.append("image", imageFile);
        formData.append("text", textValue);
        formData.append("voice_type", voiceType.value);
        formData.append("quality", quality.value);

        try {
            const response = await fetch("/generate", {
                method: "POST",
                body: formData
            });

            const data = await response.json();

            if (!response.ok) {
                showStatus(data.message || "Server error occurred.");
                return;
            }

            if (data.status === "success" && data.video_url) {
                showStatus(data.message || "Video generated successfully.");
                showVideo(data.video_url);
            } else {
                showStatus(data.message || "Something went wrong.");
            }
        } catch (error) {
            console.error("Fetch error:", error);
            showStatus("Error connecting to backend.");
        } finally {
            setLoading(false);
        }
    });
});