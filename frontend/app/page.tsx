"use client"
import toast from "react-hot-toast";
import api from "./api";
import { useEffect, useState } from "react";
type Transaction = {
  id:string;
  text:string;
  amount:number;
  created_at:string
}
export default function Home() {
  const [transactions,setTransactions ]=useState<Transaction[]>([])
  const getTransactions= async()=>{
    try{
      const res=await api.get<Transaction[]>("transactions/")
      setTransactions(res.data)
      toast.success("Transactions chargées")
    }catch(error) {
      console.error("Erreur de chargement", error)
      toast.error("ERREUR", {
  id: "transactions-error",
});

    }
  }
useEffect(()=>{
  getTransactions();
},[]);

  return (
    <div className="btn btn-sm">
      test
    </div>
  );
}
