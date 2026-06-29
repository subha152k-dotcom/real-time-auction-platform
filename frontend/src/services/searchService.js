import api from "./api";

export const searchAuctions = async (data) => {
  const response = await api.post(
    "/search/auctions",
    data
  );

  return response.data;
};