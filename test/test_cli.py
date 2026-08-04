import pytest
import sys
import os
from unittest.mock import patch, Mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cli import InventoryCLI


@pytest.fixture
def cli():
    return InventoryCLI(base_url="http://localhost:5000")


class TestInventoryCLI:
    def test_display_menu(self, cli):
        with patch('builtins.print') as mock_print:
            cli.display_menu()
            assert mock_print.call_count == 9

    def test_view_all_items_success(self, cli):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {'id': 1, 'name': 'Test', 'barcode': '123', 'price': 9.99, 'stock': 5}
        ]
        with patch.object(cli.session, 'get', return_value=mock_response):
            with patch('builtins.print') as mock_print:
                cli.view_all_items()
                assert any('Test' in str(call) for call in mock_print.call_args_list)

    def test_view_all_items_empty(self, cli):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = []
        with patch.object(cli.session, 'get', return_value=mock_response):
            with patch('builtins.print') as mock_print:
                cli.view_all_items()
                assert any('No items' in str(call) for call in mock_print.call_args_list)

    def test_view_all_items_error(self, cli):
        mock_response = Mock()
        mock_response.status_code = 500
        with patch.object(cli.session, 'get', return_value=mock_response):
            with patch('builtins.print') as mock_print:
                cli.view_all_items()
                assert any('Error' in str(call) for call in mock_print.call_args_list)

    def test_view_item_by_id_success(self, cli):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'id': 1, 'name': 'Test', 'barcode': '123'}
        with patch('builtins.input', return_value='1'):
            with patch.object(cli.session, 'get', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.view_item_by_id()
                    assert any('Test' in str(call) for call in mock_print.call_args_list)

    def test_view_item_by_id_not_found(self, cli):
        mock_response = Mock()
        mock_response.status_code = 404
        with patch('builtins.input', return_value='999'):
            with patch.object(cli.session, 'get', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.view_item_by_id()
                    assert any('not found' in str(call) for call in mock_print.call_args_list)

    def test_view_item_by_id_invalid_id(self, cli):
        with patch('builtins.input', return_value='abc'):
            with patch('builtins.print') as mock_print:
                cli.view_item_by_id()
                assert any('Invalid ID' in str(call) for call in mock_print.call_args_list)

    def test_add_item_success(self, cli):
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {'id': 1, 'name': 'New', 'barcode': '456'}
        with patch('builtins.input', side_effect=['New', '456', '10.99', '5', '', '', '']):
            with patch.object(cli.session, 'post', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.add_item()
                    assert any('added successfully' in str(call) for call in mock_print.call_args_list)

    def test_add_item_missing_name(self, cli):
        with patch('builtins.input', return_value=''):
            with patch('builtins.print') as mock_print:
                cli.add_item()
                assert any('required' in str(call) for call in mock_print.call_args_list)

    def test_add_item_invalid_price(self, cli):
        with patch('builtins.input', side_effect=['Test', '123', 'abc', '5']):
            with patch('builtins.print') as mock_print:
                cli.add_item()
                assert any('Invalid price' in str(call) for call in mock_print.call_args_list)

    def test_update_item_success(self, cli):
        mock_get_response = Mock()
        mock_get_response.status_code = 200
        mock_get_response.json.return_value = {'id': 1, 'name': 'Old', 'barcode': '123', 'price': 5.0, 'stock': 10}
        mock_patch_response = Mock()
        mock_patch_response.status_code = 200
        mock_patch_response.json.return_value = {'id': 1, 'name': 'Updated', 'barcode': '123', 'price': 5.0, 'stock': 10}
        with patch('builtins.input', side_effect=['1', 'Updated', '', '', '', '', '', '']):
            with patch.object(cli.session, 'get', return_value=mock_get_response):
                with patch.object(cli.session, 'patch', return_value=mock_patch_response):
                    with patch('builtins.print') as mock_print:
                        cli.update_item()
                        assert any('updated successfully' in str(call) for call in mock_print.call_args_list)

    def test_update_item_not_found(self, cli):
        mock_response = Mock()
        mock_response.status_code = 404
        with patch('builtins.input', return_value='999'):
            with patch.object(cli.session, 'get', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.update_item()
                    assert any('not found' in str(call) for call in mock_print.call_args_list)

    def test_update_item_no_changes(self, cli):
        mock_get_response = Mock()
        mock_get_response.status_code = 200
        mock_get_response.json.return_value = {'id': 1, 'name': 'Old', 'barcode': '123', 'price': 5.0, 'stock': 10}
        with patch('builtins.input', side_effect=['1', '', '', '', '', '', '', '']):
            with patch.object(cli.session, 'get', return_value=mock_get_response):
                with patch('builtins.print') as mock_print:
                    cli.update_item()
                    assert any('No updates' in str(call) for call in mock_print.call_args_list)

    def test_delete_item_success(self, cli):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'message': 'Item deleted successfully'}
        with patch('builtins.input', side_effect=['1', 'y']):
            with patch.object(cli.session, 'delete', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.delete_item()
                    assert any('deleted successfully' in str(call) for call in mock_print.call_args_list)

    def test_delete_item_not_found(self, cli):
        mock_response = Mock()
        mock_response.status_code = 404
        with patch('builtins.input', side_effect=['999', 'y']):
            with patch.object(cli.session, 'delete', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.delete_item()
                    assert any('not found' in str(call) for call in mock_print.call_args_list)

    def test_delete_item_cancelled(self, cli):
        with patch('builtins.input', side_effect=['1', 'n']):
            with patch('builtins.print') as mock_print:
                cli.delete_item()
                assert any('cancelled' in str(call) for call in mock_print.call_args_list)

    def test_delete_item_invalid_id(self, cli):
        with patch('builtins.input', return_value='abc'):
            with patch('builtins.print') as mock_print:
                cli.delete_item()
                assert any('Invalid ID' in str(call) for call in mock_print.call_args_list)

    def test_fetch_from_api_success(self, cli):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'name': 'Fetched Product', 'barcode': '789'}
        with patch('builtins.input', return_value='789'):
            with patch.object(cli.session, 'get', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.fetch_from_api()
                    assert any('Fetched Product' in str(call) for call in mock_print.call_args_list)

    def test_fetch_from_api_not_found(self, cli):
        mock_response = Mock()
        mock_response.status_code = 404
        with patch('builtins.input', return_value='999'):
            with patch.object(cli.session, 'get', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.fetch_from_api()
                    assert any('not found' in str(call) for call in mock_print.call_args_list)

    def test_fetch_and_add_from_api_success(self, cli):
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {'id': 1, 'name': 'Fetched', 'barcode': '789'}
        with patch('builtins.input', return_value='789'):
            with patch.object(cli.session, 'post', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.fetch_and_add_from_api()
                    assert any('successfully' in str(call) for call in mock_print.call_args_list)

    def test_fetch_and_add_from_api_not_found(self, cli):
        mock_response = Mock()
        mock_response.status_code = 404
        with patch('builtins.input', return_value='999'):
            with patch.object(cli.session, 'post', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.fetch_and_add_from_api()
                    assert any('not found' in str(call) for call in mock_print.call_args_list)

    def test_fetch_and_add_duplicate_barcode(self, cli):
        mock_response = Mock()
        mock_response.status_code = 409
        with patch('builtins.input', return_value='123'):
            with patch.object(cli.session, 'post', return_value=mock_response):
                with patch('builtins.print') as mock_print:
                    cli.fetch_and_add_from_api()
                    assert any('already exists' in str(call) for call in mock_print.call_args_list)