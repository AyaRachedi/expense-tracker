import { isAxiosError } from "axios";

export function getErrorMessage(error: unknown): string {
  if (!isAxiosError(error) || !error.response) return "Serveur injoignable";
  const data = error.response.data;
  if (data && typeof data === "object") {
    const messages = Object.values(data as Record<string, string | string[]>).flat();
    if (messages.length) return messages.join(" ");
  }
  return "Une erreur est survenue";
}