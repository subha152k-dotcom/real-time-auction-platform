import api from "./api";

export const placeBid = async (data) => {
  const response = await api.post("/bids", data);
  return response.data;
};

export const getBidHistory = async (auctionId) => {
  const response = await api.get(`/bids/${auctionId}`);
  return response.data;
};