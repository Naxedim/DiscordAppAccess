# Discord App Access

讓 Discord 的兩個桌面應用程式都能搭配 NVDA 使用：新應用程式（Phoenix）和舊應用程式。適用於 Discord 的所有語言。需要 NVDA 2025.1 或更新版本。

## 使用 Discord 的兩種方式

在 Discord 中按 NVDA+alt+n 可隨時在兩種方式之間切換；NVDA 會說出目前啟用的是哪一種。此選擇在 NVDA 重新啟動後仍會保留。

- 附加元件的方式（預設開啟）：如同網頁的瀏覽模式，並包含下文描述的所有改進。
- Discord 本身的方式：附加元件不產生頁面。您使用 Discord 本身的按鍵（Tab、方向鍵、F6）移動，Discord 的所有按鍵都會直接傳給 Discord，例如訊息上的 Q、R 或 E。

同樣的選項也在 NVDA 設定的 Discord App Access 類別中：「在 Discord 中使用瀏覽模式」。

## 按鍵

這些按鍵只在 Discord 中有效。可以在 NVDA 的「輸入手勢」中，Discord 類別下變更。

- NVDA+F5：重新朗讀整個視窗（新應用程式）。
- NVDA+F7：標題、連結、按鈕和其他元素的清單（新應用程式）。
- Escape：關閉目前所在的對話方塊；在訊息欄位中，回到瀏覽模式。
- Ctrl+End：在訊息清單中向上捲動後，回到最新的訊息。
- Applications 或 Shift+F10：目前元素的功能表；在拼字錯誤的單字上，顯示更正建議。
- NVDA+alt+f：列出訊息欄位中的拼字錯誤。
- NVDA+alt+p：在語音頻道中，報告延遲（ping）。
- Ctrl+Shift+M 和 Ctrl+Shift+D：Discord 用於麥克風和聲音的按鍵；NVDA 會說明變更了什麼。
- Ctrl+6：在此鍵輸入「-」的鍵盤（法文 AZERTY）上，開啟第 6 個伺服器。
- NVDA+alt+m：回到上一個功能表選項（舊應用程式）。
- NVDA+alt+r：儲存關於目前元素的匿名報告。
- NVDA+alt+n：在附加元件的方式和 Discord 本身的方式之間切換（瀏覽模式開啟或關閉）。

## 設定

在 NVDA 設定中，Discord App Access 類別有三個選項：

- 在 Discord 中使用瀏覽模式（預設開啟）。關閉時，附加元件不產生頁面：您使用 Discord 本身的鍵盤操作（Tab、方向鍵、F6），Discord 的所有按鍵都會直接傳給 Discord，例如訊息上的 Q、R 或 E。NVDA+alt+n 的作用相同。
- 每天在 GitHub 上檢查一次更新（附加元件來自附加元件商店時不顯示）。
- 同時提供預先發行版本（預設關閉；附加元件來自附加元件商店時不顯示）。預先發行版本是在正式版之前發布在 GitHub 上的測試版本。它們的測試較少，可能比穩定版本有更多錯誤。

## 新應用程式

- Discord 本身的鍵盤操作可以使用：F6 在各區域之間移動，Tab 在元素之間移動。與舊應用程式一樣，附加元件在其上加入瀏覽模式。
- 在 Discord 的視窗（釘選訊息、收件匣）中，NVDA 游標所在的訊息會被滑鼠停留，因此可以使用只在滑鼠停留時才出現的按鈕，例如「跳至」。Discord 必須位於前景。
- 瀏覽模式的運作方式與網頁相同：方向鍵、快速導覽鍵（H 用於訊息，D 用於區域，B 用於按鈕，K 用於連結，E 用於編輯欄位，I 用於清單項目），按 Enter 啟動。
- 頁面會自動跟隨 Discord：新訊息、頻道切換。
- 到達頻道頂端時會載入較早的訊息；長清單（好友、成員）在到達尾端時載入。
- 在伺服器或私人訊息上按 Enter 會開啟它；在頻道類別上，則摺疊或展開。
- 輸入時，拼字錯誤的單字會播放 NVDA 的錯誤音效。
- 麥克風和聲音是切換開關：按 X 可以找到它們。
- 逗號和 Shift+逗號可跳到清單或訊息的結尾或開頭。
- 如果 Discord 當機，NVDA 會提示，而不是跟著一起當機。

## 舊應用程式

- 內容功能表會完整朗讀；在使用者音量滑桿上，左右鍵調整音量，上下鍵在功能表中移動。
- 伺服器清單會自動切換到焦點模式。

## 更新

附加元件每天一次在 GitHub 上檢查新版本，並在安裝前詢問。勾選「同時提供預先發行版本」後，也會提供測試版本，並在詢問時說明。預先發行版本的測試較少，可能比穩定版本有更多錯誤。如果是從 Add-on Store 安裝的，則不會檢查：由 Store 負責更新。

## 回報問題

在發生問題的元素上按 NVDA+alt+r。報告儲存在 `%APPDATA%\nvda\discordAppAccess-reports`。報告是匿名的：在儲存檔案之前，人名、伺服器名稱與頻道名稱、訊息以及數字都會替換為中性代碼（m1、m2、0）。請連同說明一起傳送到 [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues)。

歡迎在[討論區](https://github.com/Naxedim/DiscordAppAccess/discussions)提出問題、想法和意見。

## 授權

GNU General Public License version 2。作者：Naxedim。
