import api from "./api";

export const getAllAuctions = async () => {
  const response = await api.get("/auctions");
  return response.data;
};

export const createAuction = async (data) => {
  const response = await api.post("/auctions", data);
  return response.data;
};

export const getAuctionById = async (auctionId) => {
  const response = await api.get(`/auctions/${auctionId}`);
  return response.data;
};

export const updateAuction = async (auctionId, data) => {
  const response = await api.put(`/auctions/${auctionId}`, data);
  return response.data;
};

export const deleteAuction = async (auctionId) => {
  const response = await api.delete(`/auctions/${auctionId}`);
  return response.data;
};