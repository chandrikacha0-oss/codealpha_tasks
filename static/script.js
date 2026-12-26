
const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");

const sourceLanguage = document.getElementById("sourceLanguage");
const targetLanguage = document.getElementById("targetLanguage");

const translateButton = document.getElementById("translateButton");
const copyButton = document.getElementById("copyButton");
const clearButton = document.getElementById("clearButton");
const swapButton = document.getElementById("swapButton");

const charCount = document.getElementById("charCount");
const statusMessage = document.getElementById("statusMessage");


// Update character count
inputText.addEventListener("input", () => {
    charCount.textContent = `${inputText.value.length} / 500`;
});


// Translate text
translateButton.addEventListener("click", async () => {

    const text = inputText.value.trim();
    const source = sourceLanguage.value;
    const target = targetLanguage.value;

    if (!text) {
        statusMessage.textContent = "Please enter text to translate.";
        outputText.textContent = "Your translated text will appear here...";
        return;
    }

    if (source === target) {
        outputText.textContent = text;
        statusMessage.textContent =
            "Both languages are the same.";
        return;
    }

    translateButton.disabled = true;
    translateButton.textContent = "Translating...";
    statusMessage.textContent = "Please wait, translating your text...";

    outputText.textContent = "";

    try {

        const response = await fetch("/translate", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                text: text,
                source: source,
                target: target
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Translation failed.");
        }

        outputText.textContent = result.translated_text;

        statusMessage.textContent = "Translation completed successfully!";

    } catch (error) {

        outputText.textContent =
            "Unable to translate your text.";

        statusMessage.textContent = error.message;

    } finally {

        translateButton.disabled = false;
        translateButton.textContent = "Translate Now →";
    }

});


// Copy translated text
copyButton.addEventListener("click", async () => {

    const translated = outputText.textContent;

    if (
        !translated ||
        translated === "Your translated text will appear here..." ||
        translated === "Unable to translate your text."
    ) {
        statusMessage.textContent = "Nothing to copy.";
        return;
    }

    try {
        await navigator.clipboard.writeText(translated);
        statusMessage.textContent = "Translation copied successfully!";
    } catch (error) {
        statusMessage.textContent =
            "Unable to copy. Please copy the text manually.";
    }
});


// Clear input and output
clearButton.addEventListener("click", () => {

    inputText.value = "";
    outputText.textContent = "Your translated text will appear here...";

    charCount.textContent = "0 / 500";
    statusMessage.textContent = "";

});


// Swap source and target languages
swapButton.addEventListener("click", () => {

    const source = sourceLanguage.value;
    const target = targetLanguage.value;

    sourceLanguage.value = target;
    targetLanguage.value = source;

    const translated = outputText.textContent;

    if (
        translated &&
        translated !== "Your translated text will appear here..." &&
        translated !== "Unable to translate your text."
    ) {
        inputText.value = translated;
        outputText.textContent = "Your translated text will appear here...";
        charCount.textContent = `${translated.length} / 500`;
    }

    statusMessage.textContent = "Languages swapped.";

});
