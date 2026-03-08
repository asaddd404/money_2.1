export type UserRole = 'student' | 'teacher' | 'manager' | 'admin'

export interface User {
  id: number
  email: string
  full_name: string
  role: UserRole
  is_active: boolean
  avatar_url?: string
  bio?: string
  center_id?: number
  created_at: string
}

export interface Wallet {
  id: number
  user_id: number
  available_balance: number
  held_balance: number
  total_balance: number
}

export interface Group {
  id: number
  name: string
  description?: string
  is_active: boolean
  teacher_id: number
  center_id: number
  teacher_name?: string
  student_count?: number
}

export interface Product {
  id: number
  name: string
  description?: string
  price: number
  stock: number
  image_url?: string
}

export interface Order {
  id: number
  user_id: number
  status: string
  total_amount: number
  items?: OrderItem[]
  created_at: string
}

export interface OrderItem {
  id: number
  product_id: number
  quantity: number
  unit_price: number
}

export interface LeaderboardEntry {
  rank: number
  user_id: number
  full_name: string
  total_coins: number
  avatar_url?: string
}

export interface Paginated<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}
