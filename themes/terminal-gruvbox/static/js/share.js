const copyButton = document.getElementById("copy-share-link");
const copyStatus = document.getElementById("copy-share-status");
const shareUrl = document.getElementById("copy-share-url");

copyButton.addEventListener("click", async () => {
    try {
        await navigator.clipboard.writeText(copyButton.dataset.url);
        shareUrl.hidden = true;
        copyStatus.textContent = copyButton.dataset.copied;
    } catch {
        copyStatus.textContent = copyButton.dataset.manual;
        shareUrl.hidden = false;
        shareUrl.focus();
        shareUrl.select();
    }
});

copyButton.hidden = false;
