import { useState } from 'react';
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";

export default function SearchFilters({ onFilterChange }) {

  const [filters, setFilters] = useState({
    order: 'desc',
    sortBy: 'relevance',
  });

  const handleFilterChange = (key, value) => {
    const newFilters = { ...filters, [key]: value };
    setFilters(newFilters);
    onFilterChange(newFilters);
  };

  return (
    <div className="bg-white p-8 rounded shadow space-y-6">
      <h3 className="text-lg font-semibold mb-4">Filters</h3>
      
      {/* Order Filter */}
      <div>
        <Label htmlFor="order">Order</Label>
        <RadioGroup
          id="order"
          value={filters.order}
          onValueChange={(value) => handleFilterChange('order', value)}
          className="mt-2"
        >
          <div className="flex items-center space-x-2">
            <RadioGroupItem value="asc" id="asc" />
            <Label htmlFor="asc">Ascending</Label>
          </div>
          <div className="flex items-center space-x-2">
            <RadioGroupItem value="desc" id="desc" />
            <Label htmlFor="desc">Descending</Label>
          </div>
        </RadioGroup>
      </div>

      {/* Sort By Filter */}
      <div>
        <Label htmlFor="sortBy">Sort By</Label>
        <Select
          value={filters.sortBy}
          onValueChange={(value) => handleFilterChange('sortBy', value)}
        >
          <SelectTrigger className="w-full mt-2">
            <SelectValue placeholder="Select sort criteria" />
          </SelectTrigger>
          <SelectContent className="bg-white">
            <SelectItem value="score">Score</SelectItem>
            <SelectItem value="imdb">Imdb Rating</SelectItem>
            <SelectItem value="rt">Rotten Tomatoes Rating</SelectItem>
            <SelectItem value="releaseDate">Release Date</SelectItem>
          </SelectContent>
        </Select>
      </div>

      {/* Reset Filters Button */}
      <Button
        onClick={() => onFilterChange({ order: 'desc', sortBy: 'relevance' })}
        variant="outline"
        className="w-full"
      >
        Reset Filters
      </Button>
    </div>
  );
}
