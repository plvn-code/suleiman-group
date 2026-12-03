/**
 * Company facts — from Instagram @suleiman.group («SULEIMAN GROUP | Межкомнатные двери, фасады и мебель на заказ», 46,7K).
 * Bio: «Собственное производство в Алматы · Двери и корпусная мебель на заказ · Покраска фасадов и декора · ОПТ для
 * мебельщиков и дизайнеров», link wa.me/77756010179. Address on their poster: Алматы, Айнабулак-1, 12/2. Showroom: ТЦ
 * «Строй-Сити Арка», бутик №1 (бутик №3 — ALFA DOORS). Phone on a poster: 8 702 451 77 59 (опт, скрытые двери от 120 000 ₸,
 * замер и доставка бесплатно). Delivery across Kazakhstan.
 */
export type Chat = "whatsapp" | "telegram" | "direct" | "viber";

export const site = {
  name: "Suleiman Group",
  full: "Suleiman Group",
  /** typographic wordmark (header, footer, about); set `logo` to a CSS-mask PNG in /public/brand to use a traced logo */
  logoText: "Suleiman",
  logo: "" as string,
  /** first = default language (no URL prefix) */
  langs: ["ru"] as const,
  country: "KZ" as "KZ" | "UA",
  currency: "₸",
  phone: "+7 775 601 01 79",
  phoneHref: "tel:+77756010179",
  phone2: "+7 702 451 77 59" as string,
  /** the channel orders and questions go to */
  chat: "whatsapp" as Chat,
  whatsapp: "77756010179",
  telegram: "" as string,
  instagram: "suleiman.group",
  city: { ru: "Алматы" },
  address: { ru: "Алматы, мкр. Айнабулак-1, 12/2" } as { ru: string; kz?: string },
  hours: { ru: "" } as { ru: string; kz?: string },
  mapUrl: "" as string,
  /** sizes UI: «Подберите мне» always; «По моим меркам» only for brands that sew to measure */
  measure: false,
  /** offer «Подберите мне» in the size picker (clothes); false for gadgets — no sizes → no picker */
  sizeHelp: false,
  /** what a «size» is for this store (Размер / Объём памяти / …) and the filter facet (Ткань / Серия / Материал) */
  sizeWord: { ru: "Исполнение" } as { ru: string; kz?: string },
  facetWord: { ru: "Материал" } as { ru: string; kz?: string },
  /** «вещь/вещи/вещей» (clothes) or «товар/товара/товаров» */
  unit: "item" as "thing" | "item",
  showSizeGuide: false,
  url: process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3074",
};

export const instagramUrl = `https://www.instagram.com/${site.instagram}/`;
export const directUrl = `https://ig.me/m/${site.instagram}`;
export const whatsappUrl = site.whatsapp ? `https://wa.me/${site.whatsapp}` : "";
export const telegramUrl = site.telegram ? `https://t.me/${site.telegram}` : "";
export const viberUrl = site.phoneHref ? `viber://chat?number=${encodeURIComponent(site.phoneHref.replace("tel:", ""))}` : "";

/** the main chat link; WhatsApp can carry a prefilled text, the others open the chat (the text is copied first) */
export const chatUrl = site.chat === "whatsapp" ? whatsappUrl : site.chat === "telegram" ? telegramUrl : site.chat === "viber" ? viberUrl : directUrl;
export const chatName = site.chat === "whatsapp" ? "WhatsApp" : site.chat === "telegram" ? "Telegram" : site.chat === "viber" ? "Viber" : "Direct";
export const chatPrefill = site.chat === "whatsapp";
export const chatLink = (text: string) => (chatPrefill ? `${whatsappUrl}?text=${encodeURIComponent(text)}` : chatUrl);
