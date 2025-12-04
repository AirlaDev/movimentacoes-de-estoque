'use client'

import { useState, useEffect } from 'react'
import axios from 'axios'

interface Produto {
  codigoProduto: number
  descricaoProduto: string
  estoque: number
}

interface Movimentacao {
  id: number
  codigoProduto: number
  tipo: 'ENTRADA' | 'SAIDA'
  quantidade: number
  descricao: string
  dataMovimentacao: string
  estoqueFinal: number
}

const API_URL = 'http://localhost:8000/api'

export default function Home() {
  const [produtos, setProdutos] = useState<Produto[]>([])
  const [movimentacoes, setMovimentacoes] = useState<Movimentacao[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [success, setSuccess] = useState<string | null>(null)

  const [formData, setFormData] = useState({
    codigoProduto: '',
    tipo: 'ENTRADA' as 'ENTRADA' | 'SAIDA',
    quantidade: '',
    descricao: ''
  })

  useEffect(() => {
    carregarDados()
  }, [])

  const carregarDados = async () => {
    try {
      setLoading(true)
      const [produtosRes, movimentacoesRes] = await Promise.all([
        axios.get(`${API_URL}/produtos/`),
        axios.get(`${API_URL}/movimentacoes/`)
      ])
      setProdutos(produtosRes.data)
      setMovimentacoes(movimentacoesRes.data.reverse())
      setError(null)
    } catch (err) {
      setError('Erro ao carregar dados. Certifique-se de que o backend está rodando.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setSuccess(null)

    try {
      const response = await axios.post(`${API_URL}/movimentacoes/`, {
        codigoProduto: parseInt(formData.codigoProduto),
        tipo: formData.tipo,
        quantidade: parseInt(formData.quantidade),
        descricao: formData.descricao
      })

      setSuccess(
        `Movimentação criada com sucesso! Estoque final: ${response.data.estoqueFinal} unidades`
      )
      
      setFormData({
        codigoProduto: '',
        tipo: 'ENTRADA',
        quantidade: '',
        descricao: ''
      })

      await carregarDados()
    } catch (err: any) {
      setError(
        err.response?.data?.detail || 'Erro ao criar movimentação'
      )
    }
  }

  const formatarData = (data: string) => {
    return new Date(data).toLocaleString('pt-BR')
  }

  if (loading && produtos.length === 0) {
    return <div className="loading">Carregando...</div>
  }

  return (
    <div className="container">
      <div className="header">
        <h1>📦 Sistema de Estoque</h1>
        <p>Gerencie movimentações de entrada e saída de produtos</p>
      </div>

      <div className="grid">
        <div className="card">
          <h2>Nova Movimentação</h2>
          {error && <div className="alert alert-error">{error}</div>}
          {success && <div className="alert alert-success">{success}</div>}
          
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="codigoProduto">Produto</label>
              <select
                id="codigoProduto"
                value={formData.codigoProduto}
                onChange={(e) => setFormData({ ...formData, codigoProduto: e.target.value })}
                required
              >
                <option value="">Selecione um produto</option>
                {produtos.map((produto) => (
                  <option key={produto.codigoProduto} value={produto.codigoProduto}>
                    {produto.codigoProduto} - {produto.descricaoProduto} (Estoque: {produto.estoque})
                  </option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="tipo">Tipo de Movimentação</label>
              <select
                id="tipo"
                value={formData.tipo}
                onChange={(e) => setFormData({ ...formData, tipo: e.target.value as 'ENTRADA' | 'SAIDA' })}
                required
              >
                <option value="ENTRADA">Entrada</option>
                <option value="SAIDA">Saída</option>
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="quantidade">Quantidade</label>
              <input
                type="number"
                id="quantidade"
                min="1"
                value={formData.quantidade}
                onChange={(e) => setFormData({ ...formData, quantidade: e.target.value })}
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="descricao">Descrição</label>
              <textarea
                id="descricao"
                value={formData.descricao}
                onChange={(e) => setFormData({ ...formData, descricao: e.target.value })}
                placeholder="Descreva a movimentação (ex: Compra de fornecedor, Venda para cliente, etc.)"
                required
              />
            </div>

            <button type="submit" className="btn btn-primary">
              Registrar Movimentação
            </button>
          </form>
        </div>

        <div className="card">
          <h2>Produtos em Estoque</h2>
          <table className="table">
            <thead>
              <tr>
                <th>Código</th>
                <th>Descrição</th>
                <th>Estoque</th>
              </tr>
            </thead>
            <tbody>
              {produtos.map((produto) => (
                <tr key={produto.codigoProduto}>
                  <td>{produto.codigoProduto}</td>
                  <td>{produto.descricaoProduto}</td>
                  <td><strong>{produto.estoque}</strong></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="card">
        <h2>Histórico de Movimentações</h2>
        {movimentacoes.length === 0 ? (
          <p>Nenhuma movimentação registrada ainda.</p>
        ) : (
          <table className="table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Produto</th>
                <th>Tipo</th>
                <th>Quantidade</th>
                <th>Descrição</th>
                <th>Estoque Final</th>
                <th>Data</th>
              </tr>
            </thead>
            <tbody>
              {movimentacoes.map((mov) => {
                const produto = produtos.find(p => p.codigoProduto === mov.codigoProduto)
                return (
                  <tr key={mov.id}>
                    <td>{mov.id}</td>
                    <td>
                      {produto ? `${mov.codigoProduto} - ${produto.descricaoProduto}` : mov.codigoProduto}
                    </td>
                    <td>
                      <span className={`badge badge-${mov.tipo.toLowerCase()}`}>
                        {mov.tipo}
                      </span>
                    </td>
                    <td>{mov.quantidade}</td>
                    <td>{mov.descricao}</td>
                    <td><strong>{mov.estoqueFinal}</strong></td>
                    <td>{formatarData(mov.dataMovimentacao)}</td>
                  </tr>
                )
              })}
            </tbody>
          </table>
        )}
      </div>
    </div>
  )
}

