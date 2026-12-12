const { app, BrowserWindow, shell } = require("electron");

const VIZOR_URL = "https://vizor-platform.onrender.com";
let mainWindow;

function isVizorUrl(value) {
  try {
    const url = new URL(value);
    return url.protocol === "https:" && url.hostname === "vizor-platform.onrender.com";
  } catch {
    return false;
  }
}

function openExternal(value) {
  if (/^(https?:|mailto:|tel:)/i.test(value)) {
    shell.openExternal(value).catch(() => {});
  }
}

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 1280,
    height: 860,
    minWidth: 360,
    minHeight: 600,
    show: false,
    autoHideMenuBar: true,
    backgroundColor: "#f4f8ff",
    title: "VIZOR",
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      sandbox: true
    }
  });

  mainWindow.webContents.setWindowOpenHandler(({ url }) => {
    if (isVizorUrl(url)) {
      mainWindow.loadURL(url);
    } else {
      openExternal(url);
    }
    return { action: "deny" };
  });

  mainWindow.webContents.on("will-navigate", (event, url) => {
    if (!isVizorUrl(url)) {
      event.preventDefault();
      openExternal(url);
    }
  });

  mainWindow.once("ready-to-show", () => mainWindow.show());
  mainWindow.on("closed", () => { mainWindow = null; });
  mainWindow.loadURL(VIZOR_URL);
}

app.whenReady().then(() => {
  createWindow();
  app.on("activate", () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
});

app.on("window-all-closed", () => {
  if (process.platform !== "darwin") app.quit();
});
