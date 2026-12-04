-- Aero 整合平台初始資料 (Jack 產品展示 + Merry 客戶詢價 + 共用帳號)

INSERT INTO products (id, name, category, price, specs, image_url, is_active)
VALUES
    ('P101', 'Aero 靜音無線滑鼠', '輸入裝置', 890, '雙模連線、靜音微動開關、1600 DPI', '/assets/images/aero-mouse.webp', TRUE),
    ('P102', '多功能雷射簡報筆', '簡報配件', 1290, '紅光雷射、翻頁與音量控制、USB-C 充電', '/assets/images/aero-presenter.webp', TRUE),
    ('P201', 'Aero 高速隨身碟 128GB', '儲存裝置', 690, 'USB 3.2 Gen2、鋁合金散熱機身', '/assets/images/aero-usb.webp', TRUE),
    ('P301', '旗艦降噪無線耳機', '音訊裝置', 3990, '主動式降噪 ANC、30 小時續航、藍牙 5.3', '/assets/images/aero-headphones.webp', TRUE),
    ('P401', '極輕薄商務筆電', '電腦主機', 32900, '極窄邊框螢幕、原廠保護套、1.1kg 羽量機身', '/assets/images/aero-laptop.webp', TRUE)
ON CONFLICT (id) DO NOTHING;

