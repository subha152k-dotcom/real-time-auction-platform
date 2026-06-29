import api from "./api";

export const getAuctionById = async (auctionId) => {
  const response = await api.get(`/auctions/${auctionId}`);
  return response.data;
};